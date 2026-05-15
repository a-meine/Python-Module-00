#!/usr/bin/env python3

def ft_harvest_total() -> None:
    print("Day1 harvest: ", end="")
    Harvest1: int = int(input())
    print("Day2 harvest: ", end="")
    Harvest2: int = int(input())
    print("Day3 harvest: ", end="")
    Harvest3: int = int(input())
    total_harvest: int = Harvest1 + Harvest2 + Harvest3
    print(f"Total harvest: {total_harvest}")
