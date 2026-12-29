# Video Content Indexer

Makes a video searchable by the text shown on screen and the words spoken.

- Samples one frame per second and reads on-screen text (OCR, Tesseract)
- Transcribes speech offline (Vosk)
- Searches the results in the browser

**Stack:** Python, OpenCV, Tesseract, Vosk, FFmpeg, HTML/JavaScript

## Run
Install Tesseract and FFmpeg, download a [Vosk model](https://alphacephei.com/vosk/models), and place your video at `input/your_video.mp4`.

```bash
pip install -r requirements.txt
python video_indexer.py
python -m http.server 9000
```

Open http://localhost:9000/video_search.html

<img width="1901" height="859" alt="Image" src="https://github.com/user-attachments/assets/7da9b0bc-67ec-422b-8867-8b82758d8bed" />
