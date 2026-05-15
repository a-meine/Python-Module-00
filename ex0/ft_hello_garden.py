#!/usr/bin/env python3

# print is a built-in (from modules builtins).
# text can be added either in double or ingle quotes.
# the print automatically ends with new line (\n)

def ft_hello_garden() -> None:

    community_name = "Garden Community"

    # print("Servus, Garden Community")

    print(f"Servus, {community_name}")


"""
to use it from interpreter do:
import module_name  (aka: file name)
module_name.function_name()

in this case:
import ft_hello_garden
ft_hello_garden.ft_hello_garden()
"""

"""
when running the main.y tester makes sure
to change the ending from CRLF to LF if you are on Linux

"""

"""
after editing a file, instead of exit() the interpreter you can:

import importlib
importlib.reload(module_name)
"""

"""
for the evaluator:
use this command: touch test && cp ex*/* test
"""
