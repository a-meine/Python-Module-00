#!/usr/bin/env pythn3

import string as st


def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if (unit != "packets" and unit != "grams" and unit != "area"):
        print("Unknown unit type")
        return
    if (unit == "packets"):
        print(f"{st.capwords(seed_type)} seeds: {quantity} packets available")
    elif (unit == "grams"):
        print(f"{st.capwords(seed_type)} seeds: {quantity} grams total")
    else:
        print(f"{st.capwords(seed_type)} seeds: ", end="")
        print(f"covers {quantity} square meters")
