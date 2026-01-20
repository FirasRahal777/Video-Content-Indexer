



import cv2, os, json, pytesseract, wave, subprocess, sys
from moviepy.editor import VideoFileClip
from vosk import Model, KaldiRecognizer


VIDEO_PATH = os.path.join("input", "your_video.mp4")
AUDIO_INTERVAL = 30
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
VOSK_MODEL_PATH = r"C:\models\vosk-model-small-en-us-0.15"
DEFAULT_FPS = 25

def is_garbage(text): return len(''.join(c for c in text if c.isalnum())) < 3

def extract_frames(video_path, output_folder="frames"):
    os.makedirs(output_folder, exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or DEFAULT_FPS
    frames = []
    frame_num = 0
    

    frames_per_second = int(round(fps))
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break

        if frame_num % frames_per_second == 0:
            path = os.path.join(output_folder, f"frame_{frame_num:04d}.jpg")
            cv2.imwrite(path, frame)
            frames.append((frame_num/fps, path))
        frame_num += 1
    
    cap.release()
    return frames, frame_num/fps, frame_num, fps, f"{int(cap.get(3))}x{int(cap.get(4))}"

def extract_text(frames):
    return [{"timestamp": t, "frame_path": p, "text": pytesseract.image_to_string(p).strip() or "[No text]"} 
            for t, p in frames]

def extract_audio(video_path, audio_path="temp.wav"):
    try: subprocess.run(["ffmpeg", "-y", "-i", video_path, "-ar", "16000", "-ac", "1", "-f", "wav", audio_path], check=True)
    except: return False
    return True

def transcribe_audio(audio_path, model_path):
    if not os.path.exists(audio_path) or not os.path.exists(model_path): return []
    wf = wave.open(audio_path, "rb")
    rec = KaldiRecognizer(Model(model_path), wf.getframerate())
    results = []
    while True:
        data = wf.readframes(4000)
        if not data: break
        if rec.AcceptWaveform(data): results.append(json.loads(rec.Result()))
    results.append(json.loads(rec.FinalResult()))
    wf.close()
    return results

def main():
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
    frames, duration, total_frames, fps, res = extract_frames(VIDEO_PATH)
    transcript = transcribe_audio("temp.wav", VOSK_MODEL_PATH) if extract_audio(VIDEO_PATH) else []
    with open("video_index.json", "w") as f:
        json.dump({
            "metadata": {"fps": fps, "frame_count": total_frames, "duration": duration, "resolution": res},
            "frames": extract_text(frames),
            "transcripts": transcript
        }, f, indent=2)

if __name__ == "__main__":
    main()