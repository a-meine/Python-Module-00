#!/usr/bin/env python3

def ft_water_reminder() -> None:
    print("Days since last watering: ", end="")
    age: int = int(input())
    if (age > 2):
        print("Water the plants!")
    else:
        print("Plants are fine")
