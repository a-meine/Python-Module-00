#!/usr/bin/env python3

# def ft_count_harvest_recursive() -> None:
#     print("Days until harvest: ", end="")
#     count: int = int(input())
#     for i in range(count):
#         if (i < count):
#             ft_print_day(i)
#     print("Harvest time!")


# def ft_print_day(i: int) -> None:
#     print(f"Day {i + 1}")
#     for i in range(1000000):
#         for i in range(20):
#             i = i + 1

def ft_count_harvest_recursive() -> None:
    print("Days until harvest: ", end="")
    count: int = int(input())

    def ft_print_day(count: int) -> None:
        if (count > 1):
            ft_print_day(count - 1)
        print(f"Day {count}")
        for i in range(1000000):
            for i in range(20):
                i = i + 1

    ft_print_day(count)
    print("Harvest time!")
