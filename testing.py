import math
import pytest
from function import function

tests = [(0, 0, 0, 0.0),
         (math.pi/2, 0, 1, 2.0),
         (math.pi/4, math.pi/3, 4, 3.414213562373095),
         (math.pi/6, 1e-13, 0, 0.5),
         (math.pi/2, math.pi/2, 0, ZeroDivisionError),
         (0, 0, -1, ValueError),
         (math.pi/3, math.pi/2 + 1e-15, 4, ZeroDivisionError),]

print("Ручное тестирование функции function.py:")

for i, (a, b, c, exp) in enumerate(tests, 1):
    try:
        res = function(a, b, c)
        if isinstance(exp, float) or isinstance(exp, int):

            if abs(res - exp) < 1e-9:
                status = "Пройден"
            else:
                status = "Не пройден (ожидалось {})".format(exp)

        else:
            status = "Не пройден (ожидалось исключение, а получено {})".format(res)

    except Exception as e:
        if isinstance(exp, type) and isinstance(e, exp):
            status = "Пройден (исключение {})".format(type(e).__name__)
        else:
            status = "Не пройден (получено исключение {}, ожидалось {})".format(type(e).__name__, exp.__name__ if isinstance(exp, type) else exp)

    print(f"Тест {i}: a={a}, b={b}, c={c} -> {status}")



def test_zero():
    assert function(0, 0, 0) == 0.0

def test_sin_pi_2_cos_0_c_1():
    res = function(math.pi/2, 0, 1)
    assert res == 2.0

def test_typical_values():
    res = function(math.pi/4, math.pi/3, 4)
    exp = math.sin(math.pi/4) / math.cos(math.pi/3) + math.sqrt(4)
    assert abs(res - exp) < 1e-12

def test_very_small_b():
    res = function(math.pi/6, 1e-13, 0)
    exp = math.sin(math.pi/6) / math.cos(1e-13)
    assert abs(res - exp) < 1e-12

def test_zero_division():
    with pytest.raises(ZeroDivisionError):
        function(math.pi/2, math.pi/2, 0)

def test_neg_c():
    with pytest.raises(ValueError):
        function(0, 0, -1)

def test_cos_close_to_zero():
    with pytest.raises(ZeroDivisionError):
        function(math.pi/3, math.pi/2 + 1e-15, 4)

def test_c_zero():
    res = function(0.5, 0.2, 0)
    exp = math.sin(0.5) / math.cos(0.2)
    assert abs(res - exp) < 1e-12