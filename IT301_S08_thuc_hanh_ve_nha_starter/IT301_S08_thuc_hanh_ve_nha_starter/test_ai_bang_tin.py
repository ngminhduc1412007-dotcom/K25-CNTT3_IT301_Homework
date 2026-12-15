"""Test do AI viết kèm ai_bang_tin.py. Chạy: python -m pytest -q test_ai_bang_tin.py"""
from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    """Tạo bảng tin bằng cách nối node có sẵn (không cần post), gán head, tail, size."""
    board = NoticeBoard()
    for nid in reversed(ids):
        board.head = Node(nid, board.head)
        if board.tail is None:
            board.tail = board.head
    board.size = len(ids)
    return board


def test_remove_all_two_places():
    board = chain(["TB1", "KT2", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> TB3 -> None"
    assert board.size == 2


def test_remove_all_missing():
    board = chain(["TB1", "TB2"])
    assert remove_all(board, "TB9") == 0
    assert board.to_text() == "TB1 -> TB2 -> None"


def test_count_with_prefix():
    assert count_with_prefix(chain(["KT1", "TB2", "KT3"]), "KT") == 2
    assert count_with_prefix(chain([]), "KT") == 0


def test_oldest():
    assert oldest(chain(["TB3", "TB2", "TB1"])) == "TB1"


def test_em_remove_all_lien_nhau_va_tail():
    board = chain(["KT1", "TB1", "TB1", "TB2", "TB1"])
    assert remove_all(board, "TB1") == 3
    assert board.to_text() == "KT1 -> TB2 -> None"
    assert board.tail.value == "TB2"
    assert board.size == 2


def test_em_count_with_prefix_bien():
    assert count_with_prefix(chain(["TB1", "TB2"]), "KT") == 0
    assert count_with_prefix(chain(["KT1", "KT2"]), "KT") == 2
    assert count_with_prefix(chain(["KT1", "TB2"]), "") == 2


def test_em_oldest_rong():
    assert oldest(NoticeBoard()) is None
