//! TinyASR adapter for Handy's isolated worker. Same framed protocol and lifecycle
//! as the normal engine, with 16 kHz mono samples and an explicitly selected language.
use super::{write_message, Incoming, LoadedInfo, Request, Response};
use sha2::{Digest, Sha256};
use std::{
    io::{self, Write},
    path::Path,
    sync::mpsc::Receiver,
};
use tinyasr::{Event, Files, Models, Session, Transcription, Word};
use transcribe_cpp::{Capabilities, RunOptions, StreamText, StreamUpdate, Transcript};

// Audio clipped at the start of speech (in particular after Handy's VAD)
// can lose the first word. Prime the recognizer with one silent chunk.
// These samples never contribute to Handy's elapsed time or buffered audio.
static PREROLL: [f32; 5120] = [0.; 5120];

const VAD: &[u8] = include_bytes!(concat!(
    env!("CARGO_MANIFEST_DIR"),
    "/vendor/tinyasr/models/silero_vad.onnx"
));
const PAR: &[u8] = include_bytes!(concat!(
    env!("CARGO_MANIFEST_DIR"),
    "/vendor/tinyasr/models/tinypar.tpar"
));

pub(super) fn load(path: &Path) -> Result<(Models, LoadedInfo), String> {
    let asr = std::fs::read(path).map_err(|e| e.to_string())?;
    if format!("{:x}", Sha256::digest(&asr)) != crate::managers::model::TINYASR_HASH {
        return Err("TinyASR checksum mismatch. Download the EN/RU/UK model again.".into());
    }
    let mut model = Models::load(Files {
        asr: &asr,
        vad: VAD,
    })?;
    model.set_para(Some(PAR))?;
    model.set_threads(std::thread::available_parallelism().map_or(2, |n| n.get().min(4)));
    let languages: Vec<String> = model.langs().into_iter().map(str::to_owned).collect();
    let info = LoadedInfo {
        arch: "tinyasr".into(),
        variant: "en-ru-uk".into(),
        backend: "CPU".into(),
        device: "TinyASR CPU".into(),
        device_uuid: None,
        on_gpu: false,
        supports_initial_prompt: false,
        supports_long_form: true,
        supports_vocabulary: true,
        capabilities: Capabilities {
            native_sample_rate: 16000,
            languages,
            translate_target_languages: vec![],
            max_timestamp_kind: Default::default(),
            supports_language_detect: false,
            supports_translate: false,
            supports_streaming: true,
            supports_spec_decode: false,
            max_audio_ms: 0,
        },
    };
    Ok((model, info))
}

fn append(s: &mut String, words: &[Word], has_prefix: bool) {
    for w in words {
        if w.text.is_empty() {
            continue;
        }
        if (!s.is_empty() || has_prefix)
            && !w.join
            && !w.text.starts_with(char::is_whitespace)
            && !s.ends_with(char::is_whitespace)
        {
            s.push(' ');
        }
        s.push_str(&w.text);
    }
}

pub(super) fn batch(model: &Models, pcm: &[f32], run: &RunOptions) -> Result<Transcript, String> {
    let lang = run.language.as_deref().unwrap_or("en");
    let mut tx = Transcription::new(model, lang, tinyasr::DEFAULT_BEAM)?;
    let phrases: Vec<&str> = run.vocabulary.iter().map(String::as_str).collect();
    tx.set_context_phrases(&phrases, tinyasr::DEFAULT_CONTEXT_SCORE);
    tx.push(&PREROLL);
    let mut text = String::new();
    for block in pcm.chunks(16000 * 10) {
        tx.push(block);
        for words in tx.by_ref() {
            append(&mut text, &words, false);
        }
    }
    tx.finish();
    for words in tx {
        append(&mut text, &words, false);
    }
    Ok(Transcript {
        raw_text: text.clone(),
        text,
        language: Some(lang.into()),
        ..Default::default()
    })
}

pub(super) fn stream(
    model: &Models,
    run: &RunOptions,
    rx: &Receiver<Incoming>,
    out: &mut impl Write,
) -> io::Result<()> {
    let lang = run.language.as_deref().unwrap_or("en");
    let mut s = match Session::new(model, lang, Default::default()) {
        Ok(s) => s,
        Err(e) => return write_message(out, &Response::Error(e), None),
    };
    let phrases: Vec<&str> = run.vocabulary.iter().map(String::as_str).collect();
    s.set_context_phrases(&phrases, tinyasr::DEFAULT_CONTEXT_SCORE);
    write_message(out, &Response::Ok, None)?;
    let _ = s.push(&PREROLL);
    let mut text = StreamText::default();
    let mut update = StreamUpdate::default();
    let mut samples = 0i64;
    while let Ok(Incoming { request, pcm }) = rx.recv() {
        let (events, finish) = match request {
            Request::Feed => {
                samples += pcm.len() as i64;
                (s.push(&pcm), None)
            }
            Request::Finalize { want_language } => (s.finish(), Some(want_language)),
            Request::StreamReset => return write_message(out, &Response::Ok, None),
            _ => {
                write_message(
                    out,
                    &Response::Error("TinyASR session is active".to_string()),
                    None,
                )?;
                continue;
            }
        };
        update.input_received_ms = samples / 16;
        update.committed_changed = false;
        update.tentative_changed = false;
        for event in events {
            match event {
                Event::Commit(words) | Event::Replace(words) if words.is_empty() => {}
                Event::Commit(words) => {
                    if let Some(w) = words.last() {
                        update.audio_committed_ms =
                            ((w.end * 1000.) as i64 - PREROLL.len() as i64 / 16).max(0);
                    }
                    append(&mut text.committed, &words, false);
                    text.tentative.clear();
                    update.committed_changed = true;
                    update.tentative_changed = true;
                }
                Event::Replace(words) => {
                    text.committed.clear();
                    append(&mut text.committed, &words, false);
                    text.tentative.clear();
                    update.committed_changed = true;
                    update.tentative_changed = true;
                }
                Event::Partial { open, tail } => {
                    text.tentative.clear();
                    append(&mut text.tentative, &open, !text.committed.is_empty());
                    append(&mut text.tentative, &tail, !text.committed.is_empty());
                    update.tentative_changed = true;
                }
                Event::Eou { .. } => {}
            }
        }
        update.is_final = finish.is_some();
        update.result_changed = update.committed_changed || update.tentative_changed;
        if update.is_final {
            update.audio_committed_ms = update.input_received_ms;
        }
        update.buffered_ms = (update.input_received_ms - update.audio_committed_ms).max(0);
        if update.result_changed || update.is_final {
            text.full = text.display();
            update.revision += 1;
        }
        if let Some(want_language) = finish {
            return write_message(
                out,
                &Response::Finalized {
                    update,
                    text,
                    language: want_language.then(|| lang.to_owned()),
                },
                None,
            );
        }
        write_message(
            out,
            &Response::Fed {
                update,
                text: update.result_changed.then(|| text.clone()),
            },
            None,
        )?;
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    fn word(text: &str, join: bool) -> Word {
        Word {
            text: text.into(),
            start: 0.,
            end: 0.,
            join,
        }
    }

    #[test]
    fn spacing_across_partial_and_paragraph_boundaries() {
        let mut text = String::new();
        append(&mut text, &[word("Привет", false), word("!", true)], false);
        append(
            &mut text,
            &[word("\n\nЯк", false), word("справи?", false)],
            false,
        );
        assert_eq!(text, "Привет!\n\nЯк справи?");
        let mut pending = String::new();
        append(&mut pending, &[word("Hello", false)], true);
        assert_eq!(pending, " Hello");
    }

    #[test]
    fn corrupt_weights_fail_before_decoding() {
        let f = tempfile::NamedTempFile::new().expect("create test file");
        assert!(matches!(load(f.path()), Err(e) if e.contains("checksum")));
    }

    #[test]
    #[ignore = "prepare-tinyasr.py --weights"]
    fn packaged_model_accepts_all_advertised_languages_and_ignores_silence() {
        let (model, info) = load(Path::new(concat!(
            env!("CARGO_MANIFEST_DIR"),
            "/vendor/tinyasr/models/en-ru-uk.tzf"
        )))
        .expect("load model");
        assert!(!info.on_gpu);
        assert!(info.capabilities.supports_streaming);
        for lang in ["ru", "uk", "en"] {
            let options = RunOptions {
                language: Some(lang.into()),
                ..Default::default()
            };
            let result = batch(&model, &[0.; 16000], &options).expect("recognize silence");
            assert!(result.text.is_empty());
            assert_eq!(result.language.as_deref(), Some(lang));
            assert!(Session::new(&model, lang, Default::default()).is_ok());
        }
    }
}
