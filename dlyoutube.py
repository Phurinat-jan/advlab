import yt_dlp
from pathlib import Path


def download_youtube_video(url):
    download_dir = Path("downloads")
    download_dir.mkdir(exist_ok=True)

    ydl_opts = {
        "format": (
            "bv*[ext=mp4]+ba[ext=m4a]/"
            "bv*+ba/"
            "best"
        ),

        "merge_output_format": "mp4",

        "outtmpl": str(download_dir / "%(title)s.%(ext)s"),

        "extractor_args": {
            "youtube": {
                "player_client": ["mweb"]
            }
        },

        "noprogress": False,

        # ไม่หยุดทั้งโปรแกรมหากเจอ error
        "ignoreerrors": False,

        # retry
        "retries": 10,
        "fragment_retries": 10,

        # network timeout
        "socket_timeout": 30,

        # ให้ yt-dlp ใช้ ffmpeg สำหรับ merge
        "postprocessors": [
            {
                "key": "FFmpegVideoRemuxer",
                "preferedformat": "mp4",
            }
        ],
    }

    try:
        print("\nกำลังเตรียมดาวน์โหลด...")
        print(f"URL: {url}")
        print("PO Token Provider: bgutil")
        print("-" * 50)

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        print("-" * 50)
        print("ดาวน์โหลดเสร็จสิ้น!")
        print(f"ไฟล์อยู่ที่: {download_dir.resolve()}")

    except yt_dlp.utils.DownloadError as e:
        print("\nดาวน์โหลดไม่สำเร็จ")
        print(f"รายละเอียด: {e}")

    except Exception as e:
        print("\nเกิดข้อผิดพลาด")
        print(f"รายละเอียด: {e}")


if __name__ == "__main__":
    video_url = input("URL ของ YouTube: ").strip()

    if not video_url:
        print("กรุณาใส่ URL ของ YouTube")
    else:
        download_youtube_video(video_url)
