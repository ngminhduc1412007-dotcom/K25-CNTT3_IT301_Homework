"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import sys


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    cleaned = text.strip()
    parts = cleaned.split()
    if len(parts) != 2:
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    sku_part, qty_part = parts
    # SKU phải gồm 4-10 ký tự chữ cái hoặc chữ số ASCII
    if not (sku_part.isascii() and sku_part.isalnum() and 4 <= len(sku_part) <= 10):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    if not qty_part.lower().startswith("x"):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    qty_str = qty_part[1:]
    if not (qty_str.isascii() and qty_str.isdigit()):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    qty = int(qty_str)
    if not (1 <= qty <= 50):
        raise ValueError(f"Dòng sản phẩm sai dạng: {cleaned}")

    return (sku_part.upper(), qty)


def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku, qty = parse_line(text)
    new_qty = cart.get(sku, 0) + qty
    if new_qty > 50:
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
    cart[sku] = new_qty
    return (sku, new_qty)


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()
    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")
    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    raw_lines = pasted.split(";")
    parsed_items = []
    temp_counts = {}

    # Kiểm tra toàn bộ dòng trước khi cập nhật giỏ để đảm bảo không thay đổi giỏ nếu có lỗi
    for line in raw_lines:
        sku, qty = parse_line(line)
        current_qty = temp_counts.get(sku, cart.get(sku, 0))
        if current_qty + qty > 50:
            raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
        temp_counts[sku] = current_qty + qty
        parsed_items.append((sku, qty))

    for sku, qty in parsed_items:
        cart[sku] = cart.get(sku, 0) + qty

    return len(parsed_items)


def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    report = []
    for n in sizes:
        skus = [f"HS{i:06d}" for i in range(n)]
        sku_set = set(skus)
        sku_dict = dict.fromkeys(skus, 1)
        report.append((n, sys.getsizeof(skus), sys.getsizeof(sku_set), sys.getsizeof(sku_dict)))
    return report
