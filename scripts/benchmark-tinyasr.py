"""Benchmark downloaded Handy models on one WAV. Prints timings only."""
import argparse
import json
from pathlib import Path
import statistics
import subprocess
import wave


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    parser.add_argument("wav", type=Path)
    parser.add_argument("models", nargs="+", help="Exact Handy IDs or model filenames")
    args = parser.parse_args()
    with wave.open(str(args.wav), "rb") as wav:
        if (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) != (16000, 1, 2):
            parser.error("Use a mono 16 kHz 16-bit PCM WAV")

    def cli(*options):
        run = subprocess.run(
            [str(args.executable.resolve()), *options, "--json"],
            capture_output=True,
            timeout=300,
        )
        if run.returncode:
            raise SystemExit(f"Handy exited with status {run.returncode}")
        return json.loads(run.stdout)

    downloaded = [m for m in cli("--list-models") if m["is_downloaded"]]
    for key in args.models:
        matches = [m for m in downloaded if key in (m["id"], m["filename"])]
        if len(matches) != 1:
            parser.error(f"Expected one downloaded model for {key}")
        model = matches[0]
        d = cli("--transcribe-file", str(args.wav.resolve()), "--model", model["id"],
                "--repeat", "8")
        times = d["transcribe_ms"]
        if len(times) != 8 or not d["text"].strip():
            raise SystemExit(f"Expected eight timings and a transcript for {key}")
        median = statistics.median(times[1:])
        print(json.dumps({
            "model": model["filename"],
            "backend": d["bound_backend"],
            "audio_secs": d["audio_secs"],
            "load_ms": d["load_ms"],
            "transcribe_ms": times,
            "median_ms": median,
            "speedup": round(d["audio_secs"] * 1000 / median, 1) if median else None,
        }), flush=True)


if __name__ == "__main__":
    main()
