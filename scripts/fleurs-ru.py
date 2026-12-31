"""Score Russian FLEURS locally through the Handy 0.10.3 worker protocol."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import tarfile
import time
import unicodedata

TSV_SHA = "cd54f261220f49afbb4c128633a737eca4a22f6c0a8233d3cc891478d06676e6"
AUDIO_SHA = "8a0d6a0d23c3421f50c575bcf65d875cd19dadae2f7cabb415024f81b65178b1"


def verify(path, expected):
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != expected:
        raise ValueError(f"Unexpected dataset hash for {path.name}")


def tokens(text):
    text = unicodedata.normalize("NFKC", text).casefold().replace("ё", "е")
    return re.findall("[а-яa-z0-9]+", text)


def distance(ref, hyp):
    previous = list(range(len(hyp) + 1))
    for i, a in enumerate(ref):
        row = [i + 1]
        for j, b in enumerate(hyp):
            row.append(min(previous[j + 1] + 1, row[j] + 1, previous[j] + (a != b)))
        previous = row
    return previous[-1]


def examples(tsv, audio, count):
    verify(tsv, TSV_SHA)
    verify(audio, AUDIO_SHA)
    names = {}
    seen = set()
    for line in tsv.read_text(encoding="utf-8").splitlines():
        key, name, _, reference, *_ = line.split("\t")
        if key in seen:
            continue
        seen.add(key)
        names["test/" + name] = tokens(reference)
        if len(names) == count:
            break

    clips = {}
    with tarfile.open(audio, "r|gz") as archive:
        for member in archive:
            if member.name not in names or not member.isfile():
                continue
            data = archive.extractfile(member).read()
            if struct.unpack_from("<HHI", data, 20) != (3, 1, 16000):
                raise ValueError("Expected 16 kHz mono floating point audio")
            offset = data.index(b"data", 36)
            length = struct.unpack_from("<I", data, offset + 4)[0]
            pcm = data[offset + 8:offset + 8 + length]
            if len(pcm) != length or length % 4:
                raise ValueError("Unexpected PCM length")
            clips[member.name] = pcm
    if len(clips) != count:
        raise ValueError("Failed to load all requested examples")
    return [(ref, clips[name]) for name, ref in names.items()]


def call(proc, request, pcm=b""):
    def read_section():
        size = struct.unpack("<I", proc.stdout.read(4))[0]
        return proc.stdout.read(size)

    data = json.dumps(request).encode()
    for section in (data, pcm):
        proc.stdin.write(struct.pack("<I", len(section)))
        proc.stdin.write(section)
    proc.stdin.flush()
    reply = json.loads(read_section())
    if read_section() or "Error" in reply:
        raise RuntimeError("Handy worker failed")
    return reply


def evaluate(exe, model, cases):
    proc = subprocess.Popen([str(exe.resolve()), "--transcribe-worker"],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL)
    try:
        call(proc, {"Hello": {"list_devices": False}})
        opts = {"path": str(model.absolute()), "backend": "Auto", "device": "Auto"}
        info = call(proc, {"Load": opts})["Loaded"]
        started = time.monotonic()
        errors = empty = exact = 0
        for ref, pcm in cases:
            result = call(proc, {"Run": {"options": {"language": "ru"}}}, pcm)
            hyp = tokens(result["Transcript"]["text"])
            errors += distance(ref, hyp)
            empty += not hyp
            exact += ref == hyp
        words = sum(len(ref) for ref, _ in cases)
        print(json.dumps(dict(model=model.name, backend=info["backend"], n=len(cases),
                              words=words, edits=errors, empty=empty, exact=exact,
                              wer=round(100 * errors / words, 2),
                              seconds=round(time.monotonic() - started, 1))), flush=True)
    finally:
        proc.stdin.close()
        proc.wait(timeout=15)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    parser.add_argument("tsv", type=Path)
    parser.add_argument("audio", type=Path)
    parser.add_argument("models", nargs="+", type=Path)
    parser.add_argument("--count", type=int, default=100)
    args = parser.parse_args()
    cases = examples(args.tsv, args.audio, args.count)
    print("Audio seconds", round(sum(len(pcm) for _, pcm in cases) / 64000, 2), flush=True)
    for model in args.models:
        evaluate(args.executable, model, cases)
