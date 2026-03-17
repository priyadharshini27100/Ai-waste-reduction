import pandas as pd

def detect_surplus(data):

    data["leftover"] = data["prepared_qty"] - data["sold_qty"]

    surplus_food = data[data["leftover"] > 0]

    return surplus_food