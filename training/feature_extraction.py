from __future__ import annotations

from pathlib import Path

import librosa
import numpy as np


SAMPLE_RATE = 16_000


def load_audio(path: Path, sample_rate: int = SAMPLE_RATE) -> np.ndarray:
    audio, _ = librosa.load(path, sr=sample_rate, mono=True)
    return audio


def extract_mfcc(
    path: Path,
    sample_rate: int = SAMPLE_RATE,
    n_mfcc: int = 40,
) -> np.ndarray:
    audio = load_audio(path, sample_rate)
    mfcc = librosa.feature.mfcc(y=audio, sr=sample_rate, n_mfcc=n_mfcc)
    return np.concatenate([mfcc.mean(axis=1), mfcc.std(axis=1)])


def extract_mel_spectrogram(
    path: Path,
    sample_rate: int = SAMPLE_RATE,
    n_mels: int = 128,
) -> np.ndarray:
    audio = load_audio(path, sample_rate)
    mel = librosa.feature.melspectrogram(y=audio, sr=sample_rate, n_mels=n_mels)
    return librosa.power_to_db(mel, ref=np.max)

