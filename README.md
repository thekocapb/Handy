# Handy + Telegram TinyASR

[Оригинальный README Handy](README.upstream.md) · [Исходный файл без изменений](https://github.com/cjpais/Handy/blob/cbde284ecdd9c157a9fea81ee7459b4967f9d840/README.md) · [English](#why-this-fork-exists)

## Зачем нужен этот форк

Чтобы диктовать на русском, украинском или английском прямо в Handy с компактной моделью [Telegram TinyASR](https://huggingface.co/TelegramMessenger/TinyASR). Она занимает **36,5 МиБ**, работает на процессоре и после загрузки распознаёт речь без интернета. Видеокарта не нужна.

| Система | Intel / AMD · x64                                                                                                                                                                                                                                                                                                                           | ARM64                                                                                                                                                                                                                                                                                                                                             |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| macOS   | [DMG](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-macOS-x64.dmg)                                                                                                                                                                                                                                   | [DMG](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-macOS-arm64.dmg) · Apple Silicon                                                                                                                                                                                                                       |
| Windows | [EXE](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-x64-setup.exe) · [MSI](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-x64.msi)                                                                                                             | [EXE](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-arm64-setup.exe) · [MSI](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-arm64.msi)                                                                                                               |
| Linux   | [AppImage](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.AppImage) · [DEB](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.deb) · [RPM](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.rpm) | [AppImage](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.AppImage) · [DEB](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.deb) · [RPM](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.rpm) |

[Инструкция по установке](docs/README.ru.md) · [Все тесты](docs/benchmarks.ru.md) · [ZIP и контрольные суммы](https://github.com/thekocapb/Handy/releases/tag/v0.10.3-tinyasr.1)

### Что изменилось по сравнению с [оригинальным Handy 0.10.3](https://github.com/cjpais/Handy/tree/v0.10.3)

- **Выбор модели.** Telegram TinyASR добавлена в каталог Handy. Если выбрать один из трёх поддерживаемых языков, при первой настройке приложение сразу предложит её. Остальные модели доступны в полном списке.
- **Распознавание.** Встроен движок [TinyASR на Rust](https://github.com/dkaraush/tinyasr). Он распознаёт готовые записи и выводит текст по мере диктовки. Поддерживаются словарь пользователя и отмена записи. Короткая пауза перед аудио помогает сохранить начало первого слова.
- **Загрузка.** Handy скачивает модель из релиза этого форка и проверяет SHA-256 при скачивании и перед использованием. Совместимый файл можно получить и из исходного проекта.
- **Отдельная установка.** У сборки свои настройки и история. Обновления скачиваются из [Releases](https://github.com/thekocapb/Handy/releases). Официальный обновлятор отключён, чтобы сохранить поддержку TinyASR.

Это независимая сборка. Сначала закройте другую копию Handy, установите сборку для своей системы, выберите язык диктовки и нажмите «Скачать» у **Telegram TinyASR**. Сборка для Mac подписана локально без нотариального заверения Apple, сборка для Windows без цифровой подписи. В Linux с обязательной проверкой подписи RPM выбирайте AppImage. [Инструкция и проверка файлов](docs/README.ru.md).

### Что показали тесты русского языка

| Тест                                   |    TinyASR | Nemotron 3.5 | Что показал результат                                                 |
| -------------------------------------- | ---------: | -----------: | --------------------------------------------------------------------- |
| Фраза 5,4 с на Apple M4                |  **61 мс** |       156 мс | TinyASR быстрее всех трёх проверенных моделей                         |
| Та же фраза на ПК с RTX 4070 SUPER     |  **87 мс** |       119 мс | TinyASR на CPU заняла 4-е место из 10. У Parakeet TDT v3 на GPU 70 мс |
| Загрузка модели на этом ПК             | **281 мс** |     1 079 мс | Самая быстрая загрузка из 10 в одном замере                           |
| Ошибки по словам на 100 записях FLEURS |  **5,97%** |       11,14% | Лучший результат у GigaAM Multi v2 с 3,29%                            |

Для короткой фразы указана медиана семи повторов после прогрева. На **72 записях живой диктовки** TinyASR была ближе к автоматической расшифровке в 46 случаях, Nemotron 3.5 в 3 случаях, ещё в 23 результат был одинаковым. У этой выборки нет ручной разметки. Для оценки ошибок по словам использован открытый набор FLEURS.

[Таблицы, методика и ограничения](docs/benchmarks.ru.md) · [Исходные замеры времени](docs/tinyasr-speed.csv) · [Сборка из исходников](BUILD.md)

---

## Why this fork exists

This independent build adds [Telegram TinyASR](https://huggingface.co/TelegramMessenger/TinyASR) to [Handy 0.10.3](https://github.com/cjpais/Handy/tree/v0.10.3) so you can dictate in Russian, Ukrainian or English with a **36.5 MiB** CPU model. Recognition works offline after the initial download, including on machines without a dedicated GPU.

| Platform | Intel / AMD · x64                                                                                                                                                                                                                                                                                                                           | ARM64                                                                                                                                                                                                                                                                                                                                             |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| macOS    | [DMG](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-macOS-x64.dmg)                                                                                                                                                                                                                                   | [DMG](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-macOS-arm64.dmg) · Apple Silicon                                                                                                                                                                                                                       |
| Windows  | [EXE](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-x64-setup.exe) · [MSI](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-x64.msi)                                                                                                             | [EXE](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-arm64-setup.exe) · [MSI](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-arm64.msi)                                                                                                               |
| Linux    | [AppImage](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.AppImage) · [DEB](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.deb) · [RPM](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.rpm) | [AppImage](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.AppImage) · [DEB](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.deb) · [RPM](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.rpm) |

[Setup and credits](docs/README.en.md) · [Full benchmarks](docs/benchmarks.md) · [ZIP archives and checksums](https://github.com/thekocapb/Handy/releases/tag/v0.10.3-tinyasr.1)

### Changes from upstream

[Original Handy README](README.upstream.md) · [Official repository](https://github.com/cjpais/Handy)

- **Model picker.** Choose any one supported language during onboarding and Handy suggests Telegram TinyASR first. All other models remain available in the full list.
- **Recognition.** The [Rust engine](https://github.com/dkaraush/tinyasr) supports batch audio, live preview, custom vocabulary and cancellation. A short silent lead-in helps preserve clipped starts.
- **Download.** Handy retrieves the model from this fork's release and verifies its SHA-256 both on download and at load time. The same file can be obtained from the upstream model repository.
- **Separate installation.** Settings and history use a separate folder. Updates come from [Releases](https://github.com/thekocapb/Handy/releases). Upstream auto-updates are disabled to preserve TinyASR support.

Quit your other Handy instance, install the matching package, choose one language and click **Download** next to Telegram TinyASR. The Mac app is ad-hoc signed without notarization. Windows builds are unsigned. Choose AppImage on systems that require signed RPMs. [Installation and verification](docs/README.en.md).

### Russian test results

| Test                                  |    TinyASR | Nemotron 3.5 | Result                                                  |
| ------------------------------------- | ---------: | -----------: | ------------------------------------------------------- |
| 5.4-second clip on Apple M4           |  **61 ms** |       156 ms | Fastest of three                                        |
| Same clip on a PC with RTX 4070 SUPER |  **87 ms** |       119 ms | Fourth of ten on CPU. Parakeet TDT v3 took 70 ms on GPU |
| Model load on the same PC             | **281 ms** |     1,079 ms | Shortest of ten single load observations                |
| Word error rate on 100 FLEURS clips   |  **5.97%** |       11.14% | GigaAM Multi v2 led with 3.29%                          |

Short-clip times are warm medians over seven runs. On **72 everyday dictations**, TinyASR was closer to an automatic reference on 46 clips, Nemotron 3.5 on 3, and 23 were tied. That sample has no manually verified transcripts. We used the public FLEURS dataset for reference-based word error rates.

[Methods, tables and limitations](docs/benchmarks.md) · [Raw timings](docs/tinyasr-speed.csv) · [Build guide](BUILD.md) · [Handy MIT license](LICENSE) · [TinyASR Apache 2.0](docs/licenses/TinyASR-Apache-2.0.txt) · [Third-party notices](docs/licenses/NOTICE.md)
