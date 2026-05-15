#!/usr/bin/env python3


def ft_plot_area() -> None:
    print("Enter length: ", end="")
    length: int = int(input())
    print("Enter width: ", end="")
    width: int = int(input())
    # print(f"Width is {width} and length is: {length}", end="")
    area: int = width * length
    print(f"area is: {area}")
