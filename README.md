# AI Voice Detector

Portfolio-quality detector for classifying speech audio as human or AI-generated.

The project uses three complementary model paths:

```text
Audio
   |
   |----> CNN on Mel spectrograms
   |----> MFCC features + XGBoost
   `----> Whisper/Wav2Vec2 embeddings + classifier
                    |
             Ensemble voting
                    |
           Human / AI prediction
```

## Project Structure

```text
AI-Voice-Detector/
├── backend/
│   ├── api/
│   ├── models/
│   ├── services/
│   ├── utils/
│   ├── main.py
│   └── requirements.txt
├── frontend/
├── dataset/
│   ├── human/
│   └── ai/
├── notebooks/
├── training/
│   ├── preprocess.py
│   ├── feature_extraction.py
│   ├── train_cnn.py
│   ├── train_xgb.py
│   ├── train_whisper.py
│   ├── ensemble.py
│   └── evaluate.py
├── models/
├── docs/
├── requirements.txt
└── README.md
```

## Day 1 Scope

- Create the clean project architecture.
- Prepare dataset folders for `human` and `ai` classes.
- Add a preprocessing pipeline for 16 kHz mono WAV conversion.
- Keep generated datasets and model artifacts out of Git.

## Dataset Plan

Target a balanced first version:

| Class | Files |
| --- | ---: |
| Human | 5,000 |
| AI | 5,000 |

Human speech sources:

- Mozilla Common Voice
- LibriSpeech

AI speech sources:

- ElevenLabs
- Microsoft Edge TTS
- Google TTS
- Piper TTS

All final files should be:

- 16 kHz
- Mono
- `.wav`
- Named as `human_0001.wav`, `human_0002.wav`, `ai_0001.wav`, `ai_0002.wav`

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

For backend-only development:

```bash
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload
```

## Preprocess Audio

Place raw source audio anywhere outside the final class folders, then run:

```bash
python training/preprocess.py --input raw_human --label human --output dataset
python training/preprocess.py --input raw_ai --label ai --output dataset
```

The script writes normalized files into `dataset/human/` or `dataset/ai/`.

## Planned Model Artifacts

The `models/` folder will later contain:

- `cnn_detector.pt`
- `xgb.pkl`
- `whisper.pkl`
- `label_encoder.pkl`
- `scaler.pkl`

