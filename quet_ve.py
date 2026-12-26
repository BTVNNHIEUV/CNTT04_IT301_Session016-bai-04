"""Quét vé vào phòng chiếu Lotte Cinema: chặn vé quét hai lần, vé lạ, thống kê khách đã vào."""


def make_show():
    """Có sẵn. Vé của suất chiếu mẫu: mã vé -> ghế, theo thứ tự bán."""
    return {"LT1001": "F07", "LT1002": "F08", "LT1003": "G01", "LT1004": "G02",
            "LT1005": "H10", "LT1006": "H11", "LT1007": "A01", "LT1008": "A02"}


def scan(tickets, scanned, code_text):
    """Quét một vé; trả ghế. scanned là set mã vé đã quét."""
    # Chuẩn hóa mã vé: bỏ khoảng trắng hai đầu, không phân biệt hoa thường
    code = code_text.strip().upper()

    # Vé không có trong dict của suất chiếu (vé lạ hoặc vé đã hoàn)
    if code not in tickets:
        raise ValueError(f"Vé không thuộc suất chiếu này: {code}")

    # Set giúp kiểm tra vé đã quét trong O(1) trung bình
    if code in scanned:
        raise ValueError(f"Vé {code} đã quét, ghế {tickets[code]}")

    scanned.add(code)
    return tickets[code]


def refund(tickets, scanned, code_text):
    """Hoàn vé chưa quét; trả ghế được trả lại."""
    code = code_text.strip().upper()

    # Chỉ hoàn được vé đang còn thuộc suất chiếu
    if code not in tickets:
        raise ValueError(f"Vé không thuộc suất chiếu này: {code}")

    # Vé đã quét thì không hoàn, vé vẫn tính là đã vào
    if code in scanned:
        raise ValueError("Vé đã quét, không hoàn được")

    # Xóa khỏi dict để ghế được mở bán lại và vé không còn thuộc suất chiếu
    return tickets.pop(code)


def arrived_line(tickets, scanned):
    """Dòng "Đã vào k/n khách"."""
    return f"Đã vào {len(scanned)}/{len(tickets)} khách"


def not_arrived(tickets, scanned):
    """List "mã (ghế)" của vé chưa quét, theo thứ tự bán."""
    # Dict tickets giữ thứ tự bán nên duyệt items() cho đúng thứ tự
    return [f"{code} ({seat})" for code, seat in tickets.items() if code not in scanned]
