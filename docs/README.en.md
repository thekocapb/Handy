# Handy + Telegram TinyASR

[Инструкция на русском](README.ru.md) · [Speed and Russian accuracy](benchmarks.md) · [Build from source](../BUILD.md)

Dictate in **Russian, Ukrainian or English** with a 36.5 MiB model that runs on the CPU. Speak into any text field, watch the live preview and release your shortcut to paste. Once the model is installed, recognition works offline.

This is a community fork of [Handy v0.10.3](https://github.com/cjpais/Handy/tree/v0.10.3) with [Telegram TinyASR](https://huggingface.co/TelegramMessenger/TinyASR) built into the model picker. It is an independent release by [@thekocapb](https://github.com/thekocapb).

## Download

| Platform              | ZIP archive                                                                                                                  | Run                                                        |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| macOS · Apple Silicon | [Download for Mac](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-macOS-arm64.zip)     | Unzip and move **Handy TinyASR.app** to Applications.      |
| Windows · x64         | [Download for Windows](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-x64.zip) | Extract the whole folder and open **handy.exe** inside it. |

[Release notes and checksums](https://github.com/thekocapb/Handy/releases/tag/v0.10.3-tinyasr.1) · [Verify the speech model](benchmarks.md#model-file)

The Mac app is ad-hoc signed and has no Apple notarization. Windows builds are unsigned. Your OS may block launch. Check the release hashes and source before deciding whether to run it. Windows needs WebView2 and the [Visual C++ x64 runtime](https://aka.ms/vs/17/release/vc_redist.x64.exe).

1. Quit any other running Handy instance to free its shortcut. This fork uses a separate settings and history folder. Other Handy models can share a Hugging Face cache.
2. Allow microphone access. On macOS, grant Accessibility for the shortcut and pasting.
3. Pick one dictation language. **Telegram TinyASR** is preselected for Russian, Ukrainian or English. Click **Download**. You can also find it under **Models**.
4. Focus a text field and use the shortcut shown in Handy. For another language, switch explicitly. This model has no built-in automatic language detection or translation.

Keep the extracted folder intact. Get future builds from [Releases](https://github.com/thekocapb/Handy/releases). The upstream updater is disabled in this fork.

## How fast and how accurate?

**Fastest of three on an Apple M4.** A 5.4-second Russian sentence took **61 ms** on a warm CPU, compared with 156 ms for Nemotron 3.5 on Metal. On a PC with an i5-13600K and RTX 4070 SUPER, TinyASR had the shortest measured load of ten models. Its warm recognition time was 87 ms, behind three GPU models.

**5.97% word error rate** on 100 Russian [FLEURS](https://huggingface.co/datasets/google/fleurs) clips, compared with 11.14% for Nemotron 3.5. The same test on macOS and Windows produced the same error counts. For a broader comparison, read the [measurements, methods and limitations](benchmarks.md) and [TinyASR's full benchmark](https://dkaraush.github.io/tinyasr/benchmark.html). The model card reports the M4 timing. A question mark indicates that Handy has no official grade for this pack.

## Implementation and credits

The existing Handy worker handles isolation and cancellation. The [TinyASR adapter](../src-tauri/src/engine_supervisor/worker/tiny_engine.rs) adds batch recognition, streaming, custom vocabulary and a short silent lead-in for clipped speech starts. Other models keep their existing engine. The download and the loader both verify the speech pack's SHA-256 digest.

- [Handy](https://github.com/cjpais/Handy) by CJ Pais and contributors · [MIT](../LICENSE) · [Original documentation](https://github.com/cjpais/Handy/blob/v0.10.3/README.md)
- [TinyASR](https://github.com/dkaraush/tinyasr/tree/c2e03f26442ab2e4b9e14c3919a85eede2f86d84) and speech weights · [Apache 2.0](licenses/TinyASR-Apache-2.0.txt)
- [Silero VAD](https://github.com/snakers4/silero-vad) · [MIT](licenses/Silero-MIT.txt) · [Notices](licenses/NOTICE.md)
