import yt_dlp
from pathlib import Path


def download_youtube_video(url):
    # เก็บไฟล์ไว้ในโฟลเดอร์ downloads
    download_dir = Path("downloads")
    download_dir.mkdir(exist_ok=True)

    ydl_opts = {
        # เลือกวิดีโอ + เสียงที่ดีที่สุด
        "format": (
            "bv*[ext=mp4]+ba[ext=m4a]/"
            "bv*+ba/"
            "best"
        ),

        # ให้ yt-dlp รวม video + audio เป็น mp4
        "merge_output_format": "mp4",

        # ชื่อไฟล์
        "outtmpl": str(download_dir / "%(title)s.%(ext)s"),

        # ใช้ mweb client ซึ่งเป็น client ที่แนะนำร่วมกับ PO Token Provider
        "extractor_args": {
            "youtube": {
                "player_client": ["mweb"]
            }
        },

        # แสดง progress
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