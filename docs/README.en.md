# Handy + Telegram TinyASR

[Инструкция на русском](README.ru.md) · [Speed and Russian accuracy](benchmarks.md) · [Build from source](../BUILD.md)

Dictate in **Russian, Ukrainian or English** with a 36.5 MiB model that runs on the CPU. Speak into any text field, watch the live preview and release your shortcut to paste. Once the model is installed, recognition works offline.

This is a community fork of [Handy v0.10.3](https://github.com/cjpais/Handy/tree/v0.10.3) with [Telegram TinyASR](https://huggingface.co/TelegramMessenger/TinyASR) built into the model picker. It is an independent release by [@thekocapb](https://github.com/thekocapb).

## Choose a package

| Platform | Intel / AMD · x64                                                                                                                                                                                                                                                                                                                           | ARM64                                                                                                                                                                                                                                                                                                                                             |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| macOS    | [DMG](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-macOS-x64.dmg)                                                                                                                                                                                                                                   | [DMG](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-macOS-arm64.dmg) · Apple Silicon                                                                                                                                                                                                                       |
| Windows  | [EXE](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-x64-setup.exe) · [MSI](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-x64.msi)                                                                                                             | [EXE](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-arm64-setup.exe) · [MSI](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-arm64.msi)                                                                                                               |
| Linux    | [AppImage](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.AppImage) · [DEB](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.deb) · [RPM](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.rpm) | [AppImage](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.AppImage) · [DEB](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.deb) · [RPM](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.rpm) |

- **Mac.** Check About This Mac. Choose ARM64 for Apple M chips or x64 for Intel. Open the DMG and drag the app to Applications. The app is ad-hoc signed without Apple notarization. macOS may block launch. [Apple's guidance](https://support.apple.com/en-us/102445).
- **Windows.** Check Settings → System → About → System type. Most Intel and AMD computers use x64. Choose ARM64 for Windows on Snapdragon. Use either the EXE installer or MSI. These builds are unsigned. If the window is blank, check [WebView2 Runtime](https://developer.microsoft.com/en-us/microsoft-edge/webview2/).
- **Linux.** Check `uname -m`. Choose x64 for `x86_64` and ARM64 for `aarch64`. Open the DEB on Debian or Ubuntu in the package manager. The RPM is unsigned. If your distribution requires signed RPMs or you want to keep an existing system-wide Handy installation, choose AppImage, mark the file executable and open it from the file manager. The system packages can share the `/usr/bin/handy` path with upstream Handy.

If the AppImage reports a missing `libEGL.so.1`, install EGL through your system package manager. The Ubuntu 24.04 package is `libegl1`. Without FUSE, mark the AppImage executable and run `APPIMAGE_EXTRACT_AND_RUN=1 ./Handy-TinyASR-Linux-x64.AppImage`. Replace `x64` with `arm64` on ARM64.

ZIP archives are also available for [Apple Silicon](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-macOS-arm64.zip) and [Windows x64](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-x64.zip). Extract the entire ZIP with its folder structure. The Windows ZIP may require [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).

## First launch

1. Quit any other running Handy instance to free its shortcut. This fork uses a separate settings and history folder. Other Handy models can share a Hugging Face cache.
2. Allow microphone access. On macOS, grant Accessibility for the shortcut and pasting.
3. **Select one dictation language.** For Russian speech, choose Russian only. Setting the interface language alone can leave dictation in English. **Telegram TinyASR** is preselected for Russian, Ukrainian or English. Click **Download**. You can also find it under **Models**.
4. Focus a text field and use the shortcut shown in Handy. For another language, switch explicitly. This model has no built-in automatic language detection or translation.

Get future builds from [Releases](https://github.com/thekocapb/Handy/releases). The upstream updater is disabled in this fork.

## How fast and how accurate?

**Fastest of three on an Apple M4.** A 5.4-second Russian sentence took **61 ms** on a warm CPU, compared with 156 ms for Nemotron 3.5 on Metal. On a PC with an i5-13600K and RTX 4070 SUPER, TinyASR had the shortest measured load of ten models. Its warm recognition time was 87 ms, behind three GPU models.

**5.97% word error rate** on 100 Russian [FLEURS](https://huggingface.co/datasets/google/fleurs) clips, compared with 11.14% for Nemotron 3.5. The same test on macOS and Windows produced the same error counts. For a broader comparison, read the [measurements, methods and limitations](benchmarks.md) and [TinyASR's full benchmark](https://dkaraush.github.io/tinyasr/benchmark.html). The model card reports the M4 timing. A question mark indicates that Handy has no official grade for this pack.

## Implementation and credits

The existing Handy worker handles isolation and cancellation. The [TinyASR adapter](../src-tauri/src/engine_supervisor/worker/tiny_engine.rs) adds batch recognition, streaming, custom vocabulary and a short silent lead-in for clipped speech starts. Other models keep their existing engine. The download and the loader both verify the speech pack's SHA-256 digest.

- [Handy](https://github.com/cjpais/Handy) by CJ Pais and contributors · [MIT](../LICENSE) · [Original documentation](https://github.com/cjpais/Handy/blob/v0.10.3/README.md)
- [TinyASR](https://github.com/dkaraush/tinyasr/tree/c2e03f26442ab2e4b9e14c3919a85eede2f86d84) and speech weights · [Apache 2.0](licenses/TinyASR-Apache-2.0.txt)
- [Silero VAD](https://github.com/snakers4/silero-vad) · [MIT](licenses/Silero-MIT.txt) · [Notices](licenses/NOTICE.md)

## Verification and manual model installation

Compare the SHA-256 of each file you downloaded against [SHA256SUMS.txt](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/SHA256SUMS.txt). Use its actual filename in the examples below. A matching hash checks file integrity. It does not authenticate the publisher.

If the model download in Handy fails, close the app, download [tinyasr-en-ru-uk.tzf](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/tinyasr-en-ru-uk.tzf), verify its hash and place it in the models directory. Keep the filename intact. Reopen the fork and select **Telegram TinyASR**. In portable mode the path is relative to the executable.

| OS       | Folder                                                                                                                          |
| -------- | ------------------------------------------------------------------------------------------------------------------------------- |
| macOS    | `~/Library/Application Support/io.github.thekocapb.handy.tinyasr/models/`                                                       |
| Windows  | `%APPDATA%\io.github.thekocapb.handy.tinyasr\models`                                                                            |
| Linux    | `$XDG_DATA_HOME/io.github.thekocapb.handy.tinyasr/models/` (default `~/.local/share/io.github.thekocapb.handy.tinyasr/models/`) |
| Portable | `Data/models/`                                                                                                                  |

```bash
# macOS
shasum -a 256 tinyasr-en-ru-uk.tzf
# Linux
sha256sum tinyasr-en-ru-uk.tzf
```

```powershell
# Windows
Get-FileHash .\tinyasr-en-ru-uk.tzf -Algorithm SHA256
```
