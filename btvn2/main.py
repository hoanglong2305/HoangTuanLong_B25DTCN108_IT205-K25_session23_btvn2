# Tác hại của việc dùng from datetime import *: gây ô nhiễm nameSpace
# nếu trong mã nguồn có 1 biến global time = 120--> câu lệnh này sẽ bị ghi đè lên biến time đó

# Hàm tối ưu hơn os.mkdir(): os.makedir()

""" 
btvn2/
├── analytics/
│   ├── __init__.py
│   └── time_validator.py
├── storage/
│   ├── __init__.py
│   ├── disk_manager.py
│   └── io_helper.py
└── main.py

"""

from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

def main():
    raw_files = [
        {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
        {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
        {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
    ]

    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA =======")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 70)

    success_count = 0
    total_files = len(raw_files)

    for file_info in raw_files:
        filename = file_info["filename"]
        size_bytes = file_info["size_bytes"]
        upload_at = file_info["upload_at"]

        print(f"\n[TỆP TIN: {filename}]")

        is_valid_date, error_msg = parse_and_inspect_date(upload_at)

        if not is_valid_date:
            print(f"  + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: {error_msg})")
            continue

        success_count += 1

        blocks = calculate_disk_blocks(size_bytes)

        file_extension = filename.split('.')[-1].lower()
        folder_name = "audio" if file_extension == "mp3" else "video"
        
        safe_create_dir(folder_name)

        print(f"  + Dung lượng thực tế: {size_bytes:,} Bytes")
        print(f"  + Số khối phân vùng (4KB Block): {blocks} Blocks")
        print(f"  + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{folder_name}')")

    print("\n" + "=" * 70)
    print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_files} tệp tin thành công. Hệ thống ổn định.")

if __name__ == "__main__":
    main()