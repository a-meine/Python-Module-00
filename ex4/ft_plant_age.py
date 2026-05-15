#!/usr/bin/env python3

def ft_plant_age() -> None:
    print("Enter plant age in days: ", end="")
    age: int = int(input())
    if (age > 60):
        print("plant ready for harvesting")
    else:
        rest: int = 61 - age
        print(f"wait for about {rest} day/s before harvesting")
