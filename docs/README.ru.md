# Handy с Telegram TinyASR

В этой независимой сборке [Handy 0.10.3](https://github.com/cjpais/Handy/tree/v0.10.3) модель [Telegram TinyASR](https://github.com/dkaraush/tinyasr) можно выбрать прямо в приложении. Она работает на процессоре, поддерживает русский, украинский и английский языки. После загрузки модели объёмом 36,5 МиБ распознавание работает без интернета.

[English](README.en.md) · [Сравнение с оригиналом](../README.md) · [Результаты тестов](benchmarks.ru.md)

## Выбор пакета

| Система | Intel / AMD · x64                                                                                                                                                                                                                                                                                                                           | ARM64                                                                                                                                                                                                                                                                                                                                             |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| macOS   | [DMG](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-macOS-x64.dmg)                                                                                                                                                                                                                                   | [DMG](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-macOS-arm64.dmg) · Apple Silicon                                                                                                                                                                                                                       |
| Windows | [EXE](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-x64-setup.exe) · [MSI](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-x64.msi)                                                                                                             | [EXE](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-arm64-setup.exe) · [MSI](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-arm64.msi)                                                                                                               |
| Linux   | [AppImage](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.AppImage) · [DEB](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.deb) · [RPM](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-x64.rpm) | [AppImage](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.AppImage) · [DEB](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.deb) · [RPM](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Linux-arm64.rpm) |

- **Mac.** В меню Apple откройте «Об этом Mac». Для чипа Apple M выбирайте ARM64, для процессора Intel выбирайте x64. Откройте DMG и перетащите приложение в «Программы». Версия не заверена Apple, поэтому система может заблокировать запуск. [Пояснения Apple](https://support.apple.com/ru-ru/102445).
- **Windows.** Архитектура указана в «Параметры → Система → О системе → Тип системы». Для большинства компьютеров с Intel или AMD подойдёт установщик EXE x64. Для Windows на Snapdragon выберите ARM64. MSI — альтернативный способ установки. Устанавливайте один вариант. Если окно пустое, проверьте [WebView2 Runtime](https://developer.microsoft.com/en-us/microsoft-edge/webview2/).
- **Linux.** Выполните `uname -m`. Для `x86_64` выберите x64, для `aarch64` выберите ARM64. На Debian и Ubuntu откройте DEB в менеджере пакетов. Для RPM-дистрибутивов доступен RPM без подписи. Если система требует подписанный пакет или вы хотите оставить установленный Handy, выберите AppImage, разрешите выполнение файла и запустите его из файлового менеджера. Системные пакеты могут занимать тот же путь `/usr/bin/handy`, что и официальная сборка.

Если AppImage сообщает об отсутствии `libEGL.so.1`, установите библиотеку EGL через менеджер пакетов системы. На Ubuntu 24.04 пакет называется `libegl1`. Если в системе нет FUSE, после выдачи права на выполнение можно запустить файл из терминала командой `APPIMAGE_EXTRACT_AND_RUN=1 ./Handy-TinyASR-Linux-x64.AppImage`. На ARM64 замените `x64` на `arm64`.

Дополнительно доступны ZIP для [Mac с Apple Silicon](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-macOS-arm64.zip) и [Windows x64](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/Handy-TinyASR-Windows-x64.zip). Распакуйте весь архив, сохранив структуру папок. Для ZIP на Windows может понадобиться [Visual C++ Redistributable](https://learn.microsoft.com/ru-ru/cpp/windows/latest-supported-vc-redist).

## Как начать диктовать

1. Закройте запущенную копию Handy, чтобы освободить сочетание клавиш. У форка отдельные настройки и история. Другие модели могут использовать общий кеш Hugging Face.
2. Откройте установленное приложение **Handy TinyASR**. Если вы выбрали ZIP для Windows, запустите **handy.exe** из распакованной папки.
3. Разрешите приложению доступ к микрофону. На Mac потребуется также доступ в разделе «Универсальный доступ» для горячих клавиш и вставки текста.
4. **Для русской речи выберите только «Русский» в списке языков диктовки.** Язык интерфейса задаётся отдельно. Если оставить список пустым, Handy может распознавать речь как английскую. Handy предложит **Telegram TinyASR** первой. Нажмите «Скачать». Если настройка уже пройдена, откройте «Модели» и выберите Telegram TinyASR.
5. Поставьте курсор в поле ввода и продиктуйте фразу с помощью горячей клавиши, указанной в Handy. Язык можно изменить в настройках. В самой модели нет автоматического определения языка и перевода.

Сборка для Windows без цифровой подписи. Если система блокирует запуск, сначала проверьте источник и контрольные суммы.

Обновления выходят в [Releases](https://github.com/thekocapb/Handy/releases). Автоматическая замена на официальную версию Handy отключена.

## Скорость и качество на русском

На Apple M4 TinyASR стала самой быстрой из трёх проверенных моделей. Фраза длиной 5,4 секунды заняла **61 мс** после загрузки модели. У Nemotron 3.5 на том же Mac получилось 156 мс.

На ПК с i5-13600K и RTX 4070 SUPER TinyASR загрузилась быстрее всех десяти моделей. После загрузки на фразу ушло 87 мс, у Parakeet TDT v3 на видеокарте — 70 мс.

На 100 записях открытого набора FLEURS доля ошибок по словам составила **5,97%** у TinyASR и **11,14%** у Nemotron 3.5. Знак вопроса в карточке означает, что для модели пока нет официальной оценки Handy.

[Результаты по моделям и методика](benchmarks.ru.md) · [Таблица разработчиков TinyASR](https://dkaraush.github.io/tinyasr/benchmark.html) · [Сборка из исходников](../BUILD.md)

## Проверка файлов и ручная установка модели

Сравните SHA-256 скачанного файла со значением в [SHA256SUMS.txt](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/SHA256SUMS.txt). В примере ниже замените имя модели на имя проверяемого файла. Совпадение суммы подтверждает целостность файла, но не личность издателя.

Если загрузка из Handy недоступна, закройте приложение, скачайте [tinyasr-en-ru-uk.tzf](https://github.com/thekocapb/Handy/releases/download/v0.10.3-tinyasr.1/tinyasr-en-ru-uk.tzf), проверьте хеш и положите файл в папку моделей. Сохраните имя файла. Вновь запустите форк и выберите **Telegram TinyASR**. В переносном режиме путь указан относительно исполняемого файла.

| Система          | Папка                                                                                                                                |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| macOS            | `~/Library/Application Support/io.github.thekocapb.handy.tinyasr/models/`                                                            |
| Windows          | `%APPDATA%\io.github.thekocapb.handy.tinyasr\models`                                                                                 |
| Linux            | `$XDG_DATA_HOME/io.github.thekocapb.handy.tinyasr/models/` (по умолчанию `~/.local/share/io.github.thekocapb.handy.tinyasr/models/`) |
| Переносной режим | `Data/models/`                                                                                                                       |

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
