"""Fetch the pinned TinyASR sources + auxiliary networks for development.

Use --weights to also prepare the optional EN/RU/UK release asset. Audio
and user settings are never read. Requires Python 3.9+ and Git 2.28+.
"""
import argparse
import gzip
import hashlib
from pathlib import Path
import subprocess

REVISION = "c2e03f26442ab2e4b9e14c3919a85eede2f86d84"
ORIGIN = "https://github.com/dkaraush/tinyasr.git"
VENDOR = Path(__file__).resolve().parents[1] / "src-tauri/vendor/tinyasr"
AUX = {
    "silero_vad.onnx": "4f4fd094f7d05a852d037c5c190c91fd2c0b87047f4f788da63ad7322e7fbc13",
    "tinypar.tpar": "e8b35212b43fd673de7fd86ced813fe44a2b126132a52b1c394d227e04917f4c",
}
WEIGHTS = "5215d4e6c90b9c119f1267862d83833ba5b6ea9c28c5df4ebefe4265e26f2f53"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=VENDOR).decode().strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", action="store_true")
    args = parser.parse_args()
    files = dict(AUX)
    if args.weights:
        files["en-ru-uk.tzf"] = WEIGHTS

    VENDOR.mkdir(parents=True, exist_ok=True)
    if not (VENDOR / ".git").exists():
        if any(VENDOR.iterdir()):
            raise SystemExit(f"Expected an empty directory at {VENDOR}")
        git("init", "--quiet")
        git("remote", "add", "origin", ORIGIN)
        git("config", "remote.origin.promisor", "true")
        git("config", "remote.origin.partialclonefilter", "blob:none")
    if git("remote", "get-url", "origin") != ORIGIN:
        raise SystemExit("Unexpected TinyASR repository")
    if subprocess.run(["git", "cat-file", "-e", REVISION + "^{commit}"],
                      cwd=VENDOR, stderr=subprocess.DEVNULL).returncode:
        git("fetch", "--depth=1", "--filter=blob:none", "origin", REVISION)
    git("sparse-checkout", "set", "--no-cone", "/src/", "/Cargo.toml",
        "/LICENSE", "/README.md", "/include/",
        *[f"/models/{name}.gz" for name in files])
    git("checkout", "--detach", REVISION)
    if git("rev-parse", "HEAD") != REVISION or git("status", "--porcelain", "--untracked-files=no"):
        raise SystemExit("Unexpected TinyASR revision or tracked changes")
    for name, digest in files.items():
        src = VENDOR / "models" / (name + ".gz")
        compressed = src.read_bytes()
        if hashlib.sha256(compressed).hexdigest() != digest:
            raise SystemExit(f"Checksum mismatch for {src}")
        dest = src.with_suffix("")
        data = gzip.decompress(compressed)
        if not dest.exists() or dest.read_bytes() != data:
            dest.write_bytes(data)
        print(hashlib.sha256(data).hexdigest(), name)


if __name__ == "__main__":
    main()
