import unittest

def area(a, h):
    '''принимает 2 числа a = сторона треугольника, h = выстота треугольника, которая опирается на сторону a.
       возвращает площадь треугольника'''
    return a * h / 2


def perimeter(a, b, c):
    '''принимает три числа a, b, c = стороны треугольника, возвращает периметр тругольника'''
    return a + b + c


class SquareTestCase(unittest.TestCase):
    def test_nul(self):
        res = perimeter(0, 0, 0)
        self.assertEqual(res, 0)
        # проверка с одним нулем
       
    def test_nuls(self):
        res = area(5, 6)
        self.assertEqual(res, 15)
        # проверка с двумя нулями
       
    def test_minus(self):
        res = perimeter(-1, -2 , -3)
        self.assertEqual(res, -6)
        # проверка с отрицательными числами
        
    def test_normal(self):
        res = perimeter(1, 3, 5)
        self.assertEqual(res, 9)
        # нормальный ввод
    
    def test_drob(self):
        res = area(1.5, 3)
        self.assertEqual(res, 2.25)
        # дробные числа