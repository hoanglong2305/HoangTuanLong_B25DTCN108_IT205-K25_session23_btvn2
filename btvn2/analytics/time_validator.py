from datetime import datetime

def parse_and_inspect_date(date_str):
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True, None
    except ValueError:
        return False, f"Định dạng ngày upload '{date_str}' không tồn tại"