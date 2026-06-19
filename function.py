import math

def function(a: float, b: float, c: float) -> float:

    if c < 0:
        raise ValueError("значение 'c' должно быть положительным")

    cos_b = math.cos(b)

    if abs(cos_b) < 1e-10:
        raise ZeroDivisionError("значение 'sin(b)' слишком близко к нулю")

    return math.sin(a) / cos_b + math.sqrt(c)

print('sin(a)/cos(b) + sqrt(c) =', function(1, 1, 9))