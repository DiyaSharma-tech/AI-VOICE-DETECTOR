from __future__ import annotations

import argparse
from pathlib import Path

import librosa
import soundfile as sf
from tqdm import tqdm


SUPPORTED_EXTENSIONS = {".wav", ".mp3", ".flac", ".m4a", ".ogg"}
TARGET_SAMPLE_RATE = 16_000


def audio_files(input_dir: Path) -> list[Path]:
    return sorted(
        path
        for path in input_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
    )


def next_index(class_dir: Path, label: str) -> int:
    existing = sorted(class_dir.glob(f"{label}_*.wav"))
    if not existing:
        return 1

    last_stem = existing[-1].stem
    try:
        return int(last_stem.split("_")[-1]) + 1
    except ValueError:
        return len(existing) + 1


def convert_file(source: Path, destination: Path) -> None:
    audio, _ = librosa.load(source, sr=TARGET_SAMPLE_RATE, mono=True)
    sf.write(destination, audio, TARGET_SAMPLE_RATE, subtype="PCM_16")


def preprocess_dataset(input_dir: Path, output_dir: Path, label: str) -> int:
    if label not in {"human", "ai"}:
        raise ValueError("label must be either 'human' or 'ai'")

    class_dir = output_dir / label
    class_dir.mkdir(parents=True, exist_ok=True)

    files = audio_files(input_dir)
    start = next_index(class_dir, label)

    for offset, source in enumerate(tqdm(files, desc=f"Preprocessing {label}")):
        destination = class_dir / f"{label}_{start + offset:04d}.wav"
        convert_file(source, destination)

    return len(files)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert raw audio into 16 kHz mono WAV files for training."
    )
    parser.add_argument("--input", required=True, type=Path, help="Raw audio folder.")
    parser.add_argument(
        "--output",
        default=Path("dataset"),
        type=Path,
        help="Dataset root containing human/ and ai/ folders.",
    )
    parser.add_argument("--label", required=True, choices=["human", "ai"])
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    count = preprocess_dataset(args.input, args.output, args.label)
    print(f"Processed {count} {args.label} files into {args.output / args.label}")


if __name__ == "__main__":
    main()

