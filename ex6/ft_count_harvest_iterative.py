#!/usr/bin/env python3

def ft_count_harvest_iterative() -> None:
    print("Days until harvest: ", end="")
    count: int = int(input())
    for i in range(1, count + 1):
        print(f"Day {i}")
        for i in range(1000000):
            for i in range(20):
                i = i + 1
    print("Harvest time!")
