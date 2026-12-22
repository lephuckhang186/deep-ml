def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    wrong_list = [abs(x - y) ** 2 for x, y in zip(forecast, actual)]
    return sum(wrong_list) / len(wrong_list)