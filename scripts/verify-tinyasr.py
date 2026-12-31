"""Test the model registry and the packaged worker on an isolated CI machine."""
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python scripts/verify-tinyasr.py PATH_TO_HANDY")
    exe = Path(sys.argv[1]).resolve(strict=True)
    scripts = Path(__file__).resolve().parent
    call = runpy.run_path(str(scripts / "fleurs-ru.py"))["call"]
    source = scripts.parent / "src-tauri/vendor/tinyasr/models/en-ru-uk.tzf"
    catalog = json.loads(subprocess.check_output(
        [str(exe), "--list-models", "--json"], timeout=90
    ))
    entry, = (row for row in catalog if row["id"] == "tinyasr-en-ru-uk")
    assert entry["filename"] == "tinyasr-en-ru-uk.tzf"
    assert entry["supports_streaming"]
    assert set(entry["supported_languages"]) == {"en", "ru", "uk"}
    assert entry["source"]["Url"]["url"].endswith("/" + entry["filename"])
    with tempfile.TemporaryDirectory() as tmp:
        pack = Path(tmp) / entry["filename"]
        shutil.copyfile(source, pack)
        proc = subprocess.Popen([str(exe), "--transcribe-worker"],
                                stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        try:
            call(proc, {"Hello": {"list_devices": False}})
            opts = {"path": str(pack), "backend": "Auto", "device": "Auto"}
            loaded = call(proc, {"Load": opts})["Loaded"]
            assert loaded["arch"] == "tinyasr" and loaded["backend"] == "CPU"
            for lang in ("ru", "uk", "en"):
                options = {"language": lang}
                silence = bytes(16000 * 4)
                batch = call(proc, {"Run": {"options": options}}, silence)
                assert not batch["Transcript"]["text"].strip()
                begin = {"StreamBegin": {"run": options, "stream": {}}}
                assert call(proc, begin) == "Ok"
                call(proc, "Feed", silence)
                assert call(proc, "StreamReset") == "Ok"
                assert call(proc, begin) == "Ok"
                call(proc, "Feed", silence)
                end = call(proc, {"Finalize": {"want_language": True}})["Finalized"]
                assert end["language"] == lang and not end["text"]["full"].strip()
            print("TinyASR package passed catalog, weight load, batch, reset and stream checks")
        finally:
            proc.stdin.close()
            proc.wait(timeout=10)


if __name__ == "__main__":
    main()
