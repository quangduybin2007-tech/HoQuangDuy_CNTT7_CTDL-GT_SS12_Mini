from ctdl import Node, LinkedQueue, LinkedStack
from lich_sac import LichSac


def kiem_tra_loi(ham, loai, thong_bao):
    try:
        ham()
    except loai as loi:
        assert str(loi) == thong_bao
    else:
        assert False, "Thiếu ngoại lệ"


def test_queue_rong():
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0 and q.to_list() == []
    assert q.head is None and q.tail is None
    kiem_tra_loi(q.dequeue, IndexError, "hàng đợi rỗng")
    kiem_tra_loi(q.peek, IndexError, "hàng đợi rỗng")
    assert q.roi_hang(1) is False


def test_queue_lay_het_them_lai():
    q = LinkedQueue()
    for x in (1, 2, 3):
        q.enqueue(x)
    assert isinstance(q.head, Node) and q.tail.value == 3
    assert q.head.next.value == 2 and q.tail.next is None
    assert q.peek() == 1 and q.size() == 3
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == [1, 2, 3]
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue(4)
    assert q.head is q.tail and q.peek() == 4


def test_queue_xoa_dau_giua_cuoi():
    q = LinkedQueue()
    for x in (1, 2, 3, 4):
        q.enqueue(x)
    assert q.roi_hang(1) is True
    assert q.head.value == 2 and q.size() == 3
    assert q.roi_hang(3) is True
    assert q.to_list() == [2, 4] and q.size() == 2
    assert q.roi_hang(4) is True
    assert q.head is q.tail and q.tail.next is None
    assert q.roi_hang(2) is True
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue(5)
    assert q.dequeue() == 5


def test_queue_xoa_trung():
    q = LinkedQueue()
    for x in (1, 2, 1, 3):
        q.enqueue(x)
    assert q.roi_hang(1) is True and q.to_list() == [2, 1, 3]
    assert q.roi_hang(9) is False and q.size() == 3


def test_stack_rong_va_lifo():
    s = LinkedStack()
    kiem_tra_loi(s.pop, IndexError, "ngăn xếp rỗng")
    kiem_tra_loi(s.peek, IndexError, "ngăn xếp rỗng")
    s.push("A")
    s.push("B")
    assert isinstance(s.head, Node) and s.head.next.value == "A"
    assert s.peek() == "B" and s.peek() == "B" and s.size() == 2
    assert s.pop() == "B" and s.pop() == "A"
    assert s.head is None and s.is_empty()


def test_stack_clear():
    s = LinkedStack()
    s.push(1)
    s.push(2)
    s.clear()
    assert s.head is None and s.size() == 0 and s.is_empty()
    s.clear()
    s.push(3)
    assert s.pop() == 3 and s.is_empty()


def test_lich_trung_va_thieu():
    l = LichSac()
    assert l.hoan_tac() is None and l.lam_lai() is None
    assert l.huy_lich("A") is False
    l.dat_lich("A")
    kiem_tra_loi(lambda: l.dat_lich("A"), ValueError, "Xe đã có lịch sạc")
    assert l.ds_lich == ["A"] and l._lich_su.size() == 1


def test_lich_khoi_phuc_vi_tri():
    l = LichSac()
    for x in ("A", "B", "C"):
        l.dat_lich(x)
    assert l.huy_lich("B") is True and l.ds_lich == ["A", "C"]
    assert l.hoan_tac() == "B" and l.ds_lich == ["A", "B", "C"]
    assert l.lam_lai() == "B" and l.ds_lich == ["A", "C"]


def test_lich_chuoi_undo_redo():
    l = LichSac()
    l.dat_lich("A")
    l.dat_lich("B")
    l.huy_lich("A")
    assert [l.hoan_tac(), l.hoan_tac(), l.hoan_tac()] == ["A", "B", "A"]
    assert l.ds_lich == [] and l.hoan_tac() is None
    assert [l.lam_lai(), l.lam_lai(), l.lam_lai()] == ["A", "B", "A"]
    assert l.ds_lich == ["B"] and l.lam_lai() is None


def test_lich_thao_tac_moi():
    l = LichSac()
    l.dat_lich("A")
    l.dat_lich("B")
    l.hoan_tac()
    assert l.huy_lich("Z") is False
    kiem_tra_loi(lambda: l.dat_lich("A"), ValueError, "Xe đã có lịch sạc")
    assert l.lam_lai() == "B"
    l.hoan_tac()
    l.dat_lich("C")
    assert l.lam_lai() is None and l.ds_lich == ["A", "C"]
    l.hoan_tac()
    assert l.huy_lich("A") is True and l.lam_lai() is None
