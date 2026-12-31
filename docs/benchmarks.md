# Russian dictation in Handy

[Download](https://github.com/thekocapb/Handy/releases/tag/v0.10.3-tinyasr.1) · [Timings CSV](tinyasr-speed.csv) · [На русском](benchmarks.ru.md) · [Setup](README.en.md)

**TinyASR was the fastest of three on the M4** for a short Russian sentence. On the Windows PC, TinyASR loaded fastest, while Parakeet TDT v3 transcribed that sentence fastest after loading. **GigaAM Multi v2 had the lowest word error rate** on our 100-clip Russian evaluation. The tests below measure different aspects of dictation.

## One short utterance

Handy 0.10.3 with the TinyASR adapter, batch recognition, Russian explicitly selected. Each model saw the same synthetic 5.399875-second WAV, mono signed 16-bit PCM at 16 kHz. Each row has one measured load and eight recognition runs in one process. The warm median excludes the first run. The real-time multiplier divides the clip duration by that median. No shortcut, microphone, live preview, post-processing or paste latency is included.

These measurements came from the initial integration before packaging and the extra model hash check at load. Disk caches were left alone. Load times are individual observations. The release build repeated the M4 test for TinyASR at 59 ms warm and 197 ms load. Different devices, models, file caches and longer recordings can change the order.

### Mac · M4, 16 GB

| Model                          | Backend | Load, ms | First run, ms | Warm median, ms | × real time |
| ------------------------------ | ------- | -------: | ------------: | --------------: | ----------: |
| **Telegram TinyASR**           | CPU     |      134 |            77 |              61 |        88.5 |
| Nemotron 3.5 Streaming 0.6B Q8 | Metal   |      290 |          1020 |             156 |        34.6 |
| Voxtral Mini 4B Realtime Q8    | Metal   |     1538 |          7172 |            3240 |         1.7 |

### Windows · Core i5-13600K and RTX 4070 SUPER

| Model                           | Backend | Load, ms | First run, ms | Warm median, ms | × real time |
| ------------------------------- | ------- | -------: | ------------: | --------------: | ----------: |
| Parakeet TDT 0.6B v3 Q8         | Vulkan  |     1544 |           104 |              70 |        77.1 |
| GigaAM v4 E2E Q8                | Vulkan  |      400 |           947 |              78 |        69.2 |
| Nemotron Labs Unified 0.6B Q8   | Vulkan  |     1309 |            96 |              79 |        68.4 |
| **Telegram TinyASR**            | CPU     |      281 |            92 |              87 |        62.1 |
| Nemotron 3.5 Streaming 0.6B Q8  | Vulkan  |     1079 |           381 |             119 |        45.4 |
| GigaAM Multi v2 E2E Q8          | Vulkan  |     1020 |           201 |             175 |        30.9 |
| Whisper Medium Q8               | Vulkan  |     1417 |           492 |             192 |        28.1 |
| Qwen3-ASR-0.6B Q8               | Vulkan  |     1902 |           205 |             198 |        27.3 |
| Qwen3-ASR-1.7B Q8               | Vulkan  |     3395 |           534 |             329 |        16.4 |
| Voxtral Mini 4B Realtime Q5_K_M | Vulkan  |     3245 |           723 |             426 |        12.7 |

Vulkan0 was verified as the NVIDIA GeForce RTX 4070 SUPER. The TinyASR adapter runs on CPU with up to four threads. This compares the backends a user gets in this setup.

### Repeating the speed test

Set Russian in Handy, install the models and pass the executable path and downloaded model IDs or filenames to [the timing script](../scripts/benchmark-tinyasr.py). For the original synthetic sentence, the following macOS example uses the Milena system voice and FFmpeg. Voice versions can change the length.

```bash
say -v Milena -o russian.aiff 'Привет! Это проверка распознавания русской речи. Завтра в десять утра у нас встреча.'
ffmpeg -i russian.aiff -ar 16000 -ac 1 -c:a pcm_s16le russian.wav
python3 scripts/benchmark-tinyasr.py "/Applications/Handy TinyASR.app/Contents/MacOS/handy" russian.wav tinyasr-en-ru-uk nemotron-3.5-asr-streaming-0.6b-Q8_0.gguf
```

## Recognition quality with reference text

We ran the packaged workers in batch mode on [Google FLEURS](https://huggingface.co/datasets/google/fleurs) Russian test audio. The first 100 distinct utterance IDs in TSV order, taking the first recording per ID, contain 1,975 reference words across 1,154.94 seconds of speech. Language was forced to Russian. The script uses the fourth TSV column and normalizes both texts with Unicode NFKC, case folding, ё → е and sequences of Russian or Latin letters or digits. Punctuation is ignored. Spelled-out numbers and digits can still differ.

**WER** is the sum of word insertions, deletions and substitutions divided by the number of reference words. Lower is better. Exact matches count clips with zero edits after normalization. The table covers the Windows build. TinyASR and Nemotron 3.5 also returned the same respective totals on the M4.

| Model                     | Word edits |  WER ↓ | Exact matches out of 100 | Time for all clips, s |
| ------------------------- | ---------: | -----: | -----------------------: | --------------------: |
| GigaAM Multi v2 E2E Q8    |         65 |  3.29% |                       68 |                  40.0 |
| GigaAM v4 E2E Q8          |         71 |  3.59% |                       60 |                  19.4 |
| Parakeet Ultra Q8         |         92 |  4.66% |                       52 |                  11.6 |
| Parakeet TDT 0.6B v3 Q8   |        105 |  5.32% |                       47 |                  13.8 |
| **TinyASR INT4**          |        118 |  5.97% |                       47 |                  10.9 |
| Whisper Medium Q8         |        124 |  6.28% |                       45 |                  22.7 |
| Nemotron Labs Unified Q8  |        137 |  6.94% |                       41 |                  10.8 |
| Qwen3 ASR 0.6B Q8         |        185 |  9.37% |                       31 |                  22.5 |
| Nemotron 3.5 Streaming Q8 |        220 | 11.14% |                       21 |                  23.6 |

All nine models returned text for each clip. Elapsed times include local worker communication and scoring, with the model already loaded. On M4 the same 100 clips took 7.5 seconds with TinyASR and 31.1 seconds with Nemotron 3.5. Small timing differences on a single pass should be treated as ties.

[Download the reference TSV](https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/ru_ru/test.tsv) and [Russian test audio](https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/ru_ru/audio/test.tar.gz) into a working directory. The [evaluation script](../scripts/fleurs-ru.py) checks their hashes and reads the archive in memory. Give it the executable and full paths to one or more unpacked models, for example

```bash
python3 scripts/fleurs-ru.py "/Applications/Handy TinyASR.app/Contents/MacOS/handy" test.tsv test.tar.gz ./tinyasr-en-ru-uk.tzf
```

The dataset is from [FLEURS, Conneau et al.](https://arxiv.org/abs/2205.12446). Our results describe this sample of read speech. They do not measure punctuation quality, speaker identification or accuracy in all acoustic conditions.

## Everyday Russian dictation

A separate local test used 72 Russian dictations from one speaker, about 8 minutes 40 seconds in total. Recordings had a Russian language tag and lasted between 0.5 and 30 seconds. There were no manually verified references. To compare models on the same material, three other recognizers produced independent candidate texts per clip. We chose the candidate with the smallest total word edit distance to the other two, breaking ties in the order Whisper Large v3 Q5_K_M, Qwen3 ASR 1.7B Q8, Voxtral Mini 4B Realtime Q5_K_M. The candidates contributed 1,212 words across all chosen texts. This measures **disagreement with an automatic reference**. Shared recognition errors, spelling conventions and related model families can bias it. Use the FLEURS table above for reference-based WER.

| Model                  | Word edits per 100 automatic reference words | Empty outputs |
| ---------------------- | -------------------------------------------: | ------------: |
| GigaAM Multi v2        |                                        11.63 |             2 |
| Parakeet Ultra         |                                        15.18 |             0 |
| GigaAM v4 E2E          |                                        15.76 |             2 |
| **TinyASR**            |                                    **16.17** |         **0** |
| Whisper Medium         |                                        16.75 |             0 |
| Parakeet TDT v3        |                                        16.83 |             0 |
| Nemotron Labs Unified  |                                        17.99 |             0 |
| Qwen3 ASR 0.6B         |                                        21.86 |             0 |
| Nemotron 3.5 Streaming |                                        31.68 |             4 |

Compared with Nemotron 3.5, TinyASR was closer to the automatic reference on 46 clips, tied on 23 and further away on 3. Only aggregate results are shared. The private audio, transcripts and per-clip metadata stay off GitHub.

## External benchmarks

The [TinyASR maintainers' full benchmark](https://dkaraush.github.io/tinyasr/benchmark.html) reports the following Russian WER percentages for up to 400 clips per benchmark. The recording selection, normalization and inference software differ from the Handy runs above.

| Model                |   FLEURS | Common Voice 17 | Common Voice 27 | GOLOS crowd | RuLibriSpeech |
| -------------------- | -------: | --------------: | --------------: | ----------: | ------------: |
| **TinyASR**          | **5.11** |        **7.58** |        **6.16** |   **16.69** |     **12.48** |
| Whisper Small        |    10.01 |           17.14 |           14.93 |       29.65 |         23.13 |
| Qwen3 ASR 0.6B       |     8.20 |           13.41 |           12.62 |       24.81 |         25.47 |
| Apple Dictation      |    10.75 |           14.17 |           14.20 |       17.40 |         21.21 |
| Whisper Large v3     |     3.37 |            5.17 |            6.10 |       14.32 |          8.82 |
| Parakeet TDT 0.6B v3 |     4.81 |            6.45 |            5.85 |        3.08 |         10.69 |
| GigaAM Multi v2      |     2.70 |            2.09 |            1.95 |        3.43 |          3.20 |

TinyASR scored better than Whisper Small, Apple Dictation and Qwen3 ASR 0.6B on all five. GigaAM Multi v2, Parakeet TDT v3 and Whisper Large v3 each had lower error rates than TinyASR on those same sets.

## Model file

The [EN/RU/UK pack](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/tinyasr-en-ru-uk.tzf) is the original [TinyASR artifact](https://github.com/dkaraush/tinyasr/blob/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/models/en-ru-uk.tzf.gz) decompressed without retraining or changing any weights. It is 38,257,705 bytes. To verify the file, compare its SHA-256 with the digest below or run `python3 scripts/prepare-tinyasr.py --weights` in the repository to retrieve and unpack the pinned source.

```text
78ab8bfdf294829dcc804ec9403283bb9ce4e69483ea59812c49ea5934b7ee69  tinyasr-en-ru-uk.tzf
```

## Installer verification

| System                                                                                                                                                | Checks                                                                                                                                                                                                                          |
| ----------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| macOS · Apple Silicon                                                                                                                                 | Mounted the DMG on an M4 and verified the ad-hoc signature. The app inside the image transcribed a Russian sentence in batch and streaming modes. Tested reset and silence. Verified the ZIP after extraction.                  |
| [macOS · Intel](https://github.com/thekocapb/Handy/actions/runs/52944913132)                                                                          | Checked the SHA-256 and DMG integrity, copied the app, verified the signature and ran the worker on an Intel machine.                                                                                                           |
| Windows · [x64](https://github.com/thekocapb/Handy/actions/runs/52944790137) and [ARM64](https://github.com/thekocapb/Handy/actions/runs/52943348763) | Installed the EXE in portable mode and MSI in normal mode. Tested both installed workers. Also tested the x64 ZIP's files on a PC with an RTX 4070 SUPER.                                                                       |
| Linux · x64                                                                                                                                           | [Installed the DEB on Ubuntu](https://github.com/thekocapb/Handy/actions/runs/52943692788). [Extracted AppImage and RPM](https://github.com/thekocapb/Handy/actions/runs/52946137031) and ran the executable from each package. |
| [Linux · ARM64](https://github.com/thekocapb/Handy/actions/runs/52946132777)                                                                          | Installed the DEB on Ubuntu. Extracted and ran the executables from the AppImage and RPM.                                                                                                                                       |

The [worker check](../scripts/verify-tinyasr.py) on clean GitHub machines exercises the model catalog, original weight loading and silent input in Russian, English and Ukrainian. It covers batch inference, cancellation and stream finalization. The [Nix build](https://github.com/thekocapb/Handy/actions/runs/52941590946) also passed.

On both [x64](https://github.com/thekocapb/Handy/actions/runs/52946467235) and [ARM64](https://github.com/thekocapb/Handy/actions/runs/52946457605), we also installed the RPM through DNF in Fedora 44 containers and launched the AppImage on Ubuntu 24.04 with `APPIMAGE_EXTRACT_AND_RUN=1` without FUSE. The worker checks passed in all four cases.

In a clean Mac profile without a selected dictation language, Handy defaulted to English and returned an empty transcript for the Russian test clip. After selecting Russian, it transcribed the full sentence.

Microphone permissions, global shortcuts and pasting depend on the desktop environment. Automated tests do not cover that entire interaction on every machine.
