import os
import requests
from flask import Flask, send_from_directory

app = Flask(__name__)

TARGET_URL = "http://line.beemax.cc:80/series/230368745814225/534391648959386/1067103.mkv"
DOWNLOAD_DIR = "./downloads"
FILENAME = "episode_5min.mkv"

os.makedirs(DOWNLOAD_DIR, exist_ok=True)
FILE_PATH = os.path.join(DOWNLOAD_DIR, FILENAME)

def download_file():
    """سحب أول 5 دقائق من الحلقة مرة واحدة عند بدء السيرفر على السحابة"""
    if not os.path.exists(FILE_PATH):
        BYTES_TO_DOWNLOAD = 100 * 1024 * 1024  # 100 MB
        print("⏱️ جاري سحب المقطع وتجهيزه على سيرفر Render السحابي...")
        headers = {
            'User-Agent': 'VLC/3.0.20 LibVLC/3.0.20',
            'Range': f'bytes=0-{BYTES_TO_DOWNLOAD}'
        }
        try:
            with requests.get(TARGET_URL, headers=headers, stream=True, timeout=30) as r:
                r.raise_for_status()
                downloaded = 0
                with open(FILE_PATH, 'wb') as f:
                    for chunk in r.iter_content(chunk_size=1024*1024):
                        if chunk:
                            f.write(chunk)
                            downloaded += len(chunk)
                            if downloaded >= BYTES_TO_DOWNLOAD:
                                break
            print("✅ تم تجهيز المقطع السحابي بنجاح!")
        except Exception as e:
            print(f"❌ خطأ أثناء السحب: {e}")

# تنفيذ التحميل فور تشغيل التطبيق
download_file()

@app.route('/stream')
def stream_file():
    return send_from_directory(DOWNLOAD_DIR, FILENAME)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
