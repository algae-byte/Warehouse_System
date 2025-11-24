import random

# BC generator for every product added
def barcode_generator():
    return f"BC:{random.randint(10**9, 10**10 - 1)}"
