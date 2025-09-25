#!/usr/bin/env python3
import os
import platform
import subprocess
from faster_whisper import WhisperModel
from tqdm import tqdm

def ffprobe_duration(path: str) -> float:
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error",
             "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            capture_output=True, text=True, check=True
        )
        return float(r.stdout.strip())
    except Exception:
        return 0.0

def detect_device() -> str:
    if platform.system().lower() == "darwin":
        try:
            _ = WhisperModel("tiny", device="metal", compute_type="int8", download_root=None)
            print("[INFO] Using Apple Metal (GPU)")
            return "metal"
        except Exception:
            pass
    print("[INFO] Using CPU")
    return "cpu"

def transcribe_file(input_file: str, model_size="medium", compute_type="int8"):
    device = detect_device()
    model = WhisperModel(model_size, device=device, compute_type=compute_type)

    total = ffprobe_duration(input_file)
    seg_iter, _ = model.transcribe(input_file, language="fi", vad_filter=True)

    transcript_lines = []
    with tqdm(total=total if total > 0 else None, unit="sec", desc=f"Transcribing {os.path.basename(input_file)}") as pbar:
        for seg in seg_iter:
            transcript_lines.append(seg.text.strip())
            if total > 0:
                pbar.update(max(0.0, seg.end - seg.start))

    return "\n".join(transcript_lines)

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    audio_exts = {".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac"}

    files = [f for f in os.listdir(script_dir) if os.path.splitext(f)[1].lower() in audio_exts]
    if not files:
        print("[INFO] Ei löytynyt äänitiedostoja samasta hakemistosta.")
        return

    for f in files:
        in_path = os.path.join(script_dir, f)
        out_path = os.path.splitext(in_path)[0] + ".txt"
        print(f"[INFO] Litteroidaan: {f} -> {os.path.basename(out_path)}")
        text = transcribe_file(in_path)
        with open(out_path, "w", encoding="utf-8") as outf:
            outf.write(text)
        print(f"[INFO] Tallennettu: {out_path}")

if __name__ == "__main__":
    main()
