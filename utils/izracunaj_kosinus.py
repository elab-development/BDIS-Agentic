# 2. Kosinusna sličnost: 1 = isto značenje, blizu 0 = nepovezano
def kosinus(a, b):
    skalarni = 0.0
    duzina_a = 0.0
    duzina_b = 0.0
    for x, y in zip(a, b):
        skalarni = skalarni + x * y
        duzina_a = duzina_a + x * x
        duzina_b = duzina_b + y * y
    return skalarni / ((duzina_a ** 0.5) * (duzina_b ** 0.5))