"""Xếp hạng sản phẩm theo điểm đánh giá trung bình trên Lazada."""


def is_valid_counts(counts):
    """Có sẵn. Hợp lệ khi là list đúng 5 số nguyên không âm (số lượt 1 sao đến 5 sao)."""
    return isinstance(counts, list) and len(counts) == 5 and all(isinstance(c, int) and c >= 0 for c in counts)


def summary(counts):
    """Trả về (tổng số sao, số lượt đánh giá) từ 5 số đếm."""
    total_stars = sum((i + 1) * c for i, c in enumerate(counts))
    total_reviews = sum(counts)
    return (total_stars, total_reviews)


def _comes_before(item_a, item_b):
    """So sánh thứ tự ưu tiên giữa hai sản phẩm có đánh giá mà không dùng phép chia."""
    code_a, stars_a, reviews_a = item_a
    code_b, stars_b, reviews_b = item_b

    # Nhân chéo để so sánh stars_a / reviews_a với stars_b / reviews_b chính xác tuyệt đối
    left = stars_a * reviews_b
    right = stars_b * reviews_a
    if left != right:
        return left > right
    if reviews_a != reviews_b:
        return reviews_a > reviews_b
    return code_a < code_b


def _insertion_sort(items, before_fn):
    """Sắp xếp chèn tại chỗ theo hàm so sánh before_fn(a, b)."""
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0 and before_fn(current, items[j]):
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current


def rank_products(products):
    """Các dòng xếp hạng: sản phẩm có đánh giá, rồi sản phẩm chưa có đánh giá, rồi dòng bỏ qua."""
    if not products:
        return []

    rated = []
    unrated = []
    ignored = []

    for code, counts in products:
        if not is_valid_counts(counts):
            ignored.append(f"Bỏ qua {code}: số đánh giá không hợp lệ")
            continue
        total_stars, total_reviews = summary(counts)
        if total_reviews == 0:
            unrated.append(code)
        else:
            rated.append((code, total_stars, total_reviews))

    _insertion_sort(rated, _comes_before)
    _insertion_sort(unrated, lambda a, b: a < b)

    lines = []
    for idx, (code, total_stars, total_reviews) in enumerate(rated, 1):
        avg = total_stars / total_reviews
        lines.append(f"{idx}. {code} | {avg:.2f} sao | {total_reviews} đánh giá")
    for code in unrated:
        lines.append(f"- {code} | chưa có đánh giá")
    lines.extend(ignored)
    return lines


if __name__ == "__main__":
    products = [("SP201", [0, 0, 1, 3, 9]), ("SP202", [0, 0, 0, 1, 1]), ("SP203", [0, 0, 1, 1, 4]),
                ("SP204", [0, 0, 0, 2, 2]), ("SP209", [0, 0, 0, 0, 0]), ("SP205", [0, 0, 0, 1, 2]),
                ("SP210", [1, 2, -1, 0, 3]), ("SP206", [2, 0, 0, 0, 0]), ("SP207", [0, 0, 0, 0, 0])]
    for line in rank_products(products):
        print(line)
