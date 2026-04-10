from yt_dlp import YoutubeDL
import os

def download_youtube_video(url, output_path="."):

    clean_url = url.split("&", 1)[0]
    ydl_opts = {
        "outtmpl": f"{clean_url}/%(title)s.%(ext)s",
        "format": "bestaudio/best"
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(clean_url, download=True)
        return ydl.prepare_filename(info)
        
    return
