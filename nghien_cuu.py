from random import Random
from statistics import median
from timeit import repeat


def main():
    size = 200_000
    rng = Random(10)
    ascending = list(range(size))
    descending = ascending[::-1]
    shuffled = ascending[:]
    rng.shuffle(shuffled)

    almost_sorted = ascending[:]
    positions = rng.sample(range(size), size // 100)
    for index in range(0, len(positions), 2):
        first, second = positions[index], positions[index + 1]
        almost_sorted[first], almost_sorted[second] = almost_sorted[second], almost_sorted[first]

    print("Dữ liệu 200.000 số | Trung vị 5 lần (ms)")
    for label, numbers in (
        ("Ngẫu nhiên", shuffled),
        ("Đã xếp", ascending),
        ("Xếp ngược", descending),
        ("Đã xếp, đảo 1% vị trí", almost_sorted),
    ):
        times = repeat(lambda: sorted(numbers), repeat=5, number=1)
        print(f"{label} | {median(times) * 1000:.3f}")

    players = [["ShadowFox", 2350], ["Bông", 1980], ["KiraVN", 2350]]
    ranked = sorted(players, key=lambda player: player[1], reverse=True)
    print("Ví dụ bằng điểm, sắp xếp giảm dần:")
    for rank, (name, points) in enumerate(ranked, start=1):
        print(f"{rank}. {name} - {points} điểm")


if __name__ == "__main__":
    main()
