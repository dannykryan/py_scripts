import sys
from yt_dlp import YoutubeDL


# ---- CONFIG ----
DOWNLOAD_FOLDER = "/home/danny/Desktop/yt-downloads"

def get_video_info(url):
    opts = {"quiet": True}
    with YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False)
    return info

def download_video(url):
    opts = {
        "format": "best",
        "outtmpl": f"{DOWNLOAD_FOLDER}/video/%(uploader)s - %(title)s.%(ext)s",
    }

    with YoutubeDL(opts) as ydl:
        ydl.download([url])


def download_audio(url):

    opts = {
        "format": "bestaudio/best",
        "outtmpl": f"{DOWNLOAD_FOLDER}/audio/%(uploader)s - %(title)s.%(ext)s",
        "prefer_ffmpeg": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
        "keepvideo": False,
        "noplaylist": True,
    }

    with YoutubeDL(opts) as ydl:
        ydl.download([url])


# ---- CLI LOGIC ----

if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage:")
        print("python3 downloader.py <url> [--audio]")
        sys.exit(1)

    url = sys.argv[1]
    flag = sys.argv[2] if len(sys.argv) > 2 else None

    if flag == "--audio":
        print("Downloading audio...")
        download_audio(url)
    else:
        print("Downloading video...")
        download_video(url)