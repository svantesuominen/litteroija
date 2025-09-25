# Litteroija

A small command-line tool that transcribes audio files in the current directory (`.mp3`, `.wav`, `.m4a`, etc.) into plain text files (`.txt`) using [faster-whisper](https://github.com/SYSTRAN/faster-whisper).

- **Language:** Finnish (hardcoded)  
- **Output:** For each audio file, a `.txt` file with the same name will be created in the same directory.  

> Vibe-coded by Svante. Use at your own risk. 🚧  

---

## Installation and Usage (with virtual environment)

### 1. Clone the repo
```bash
git clone https://github.com/svantesuominen/litteroija.git
cd litteroija
```

### 2. Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install faster-whisper tqdm
```

Make sure [ffmpeg](https://ffmpeg.org/) is installed:  
- macOS: `brew install ffmpeg`  
- Ubuntu/Debian: `sudo apt install ffmpeg`  

### 4. Usage
Place audio file(s) in the same directory as `litteroija.py` and run:

```bash
python litteroija.py
```

Example result:
```
interview.mp3  ->  interview.txt
meeting.wav    ->  meeting.txt
```

### 5. Exit the virtual environment
```bash
deactivate
```

---

## Notes
- Use entirely at your own risk.  
- This project is not actively maintained.  
- Feel free to open a PR or fork it for your own use.  
