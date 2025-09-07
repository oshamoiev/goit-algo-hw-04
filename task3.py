import random
import timeit

from insertion_sort import insertion_sort
from merge_sort import merge_sort


def main():
    data_sizes = [1_000, 10_000, 20_000]

    for data_size in data_sizes:
        data = [random.randint(0, data_size) for _ in range(data_size)]

        time_insertion_sort = timeit.timeit(lambda: insertion_sort(data[:]), number=10)
        time_merge_sort = timeit.timeit(lambda: merge_sort(data), number=10)
        time_sorted = timeit.timeit(lambda: sorted(data), number=10)

        print(f"Data Size: {data_size}")
        print(f"Insertion Sort: {time_insertion_sort * 1000:.3f} ms")
        print(f"Merge Sort: {time_merge_sort * 1000:.3f} ms")
        print(f"Sorted: {time_sorted * 1000:.3f} ms")
        print()


if __name__ == "__main__":
    main()
