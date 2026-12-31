from .contracts import Candidate
from .review import Review


def main():
    items = ("这个公式怎么推的？", "这个公司怎么退的？", "这个公式怎么用？")
    review = Review(tuple(Candidate(str(i), text, -float(i)) for i, text in enumerate(items)))
    print("模拟候选 · 未开启摄像头")
    for i, item in enumerate(review.items, 1):
        print(i, item.text)
    while not review.closed:
        key = input("1–3 选择 / y 确认 / q 取消 > ").strip().lower()
        if key in ("1", "2", "3"):
            review.highlight(int(key) - 1)
            print("选中", review.items[int(key) - 1].text)
        elif key == "q":
            review.cancel()
        elif key == "y" and review.selected is not None:
            print("草稿", review.confirm())
        else:
            print("请先选择候选或取消。")


if __name__ == "__main__":
    main()
