# Split Sound App

Downloads audio from a YouTube URL and splits/separates the sound (e.g., vocals vs instrumental).

## Setup

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install yt-dlp audio-separator customtkinter
```

## Run

### GUI

Run the file directly:

```bash
python app\gui.py
```

### CLI

```bash
python app\main.py
```

## Output folders

- `downloads\` stores the downloaded YouTube audio
- `separated\` stores the split/separated sound tracks

