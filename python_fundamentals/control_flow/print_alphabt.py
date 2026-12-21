#!/usr/bin/env python3
import string
alphabet = ""
for letter in string.ascii_lowercase:
    if letter == "q" or letter == "e":
        continue
    alphabet += letter
print("{}".format(alphabet), end="")
