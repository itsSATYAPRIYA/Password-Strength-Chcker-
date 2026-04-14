import math
import re

def calculate_entropy(password):
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"[0-9]", password):
        pool += 26
    if re.search(r"[!@#$%^&*()<>?\":{}|<>]", password):
        pool += 32


    if pool == 0:
        return 0

    return round(len(password) * math.log2(pool), 2)