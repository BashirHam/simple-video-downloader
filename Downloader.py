import os
import yt_dlp

url = input("enter video link ")
browser = input("which browser do you use ").strip().lower()
downloads_folder = os.path.join(os.path.expanduser("~"),"Downloads")
ydl_opts = {"outtmpl": os.path.join(downloads_folder, "%(id)s.%(ext)s"),
            "cookiesfrombrowser": (browser,),}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])