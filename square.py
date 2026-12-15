import unittest

def area(a):
    '''принимает одно число a = сторона квадрата, возвращает площадь квадрата'''
    return a * a


def perimeter(a):
    '''принимает одно число a = сторона квадрата, возвращает периметр квадрата'''
    return 4 * a

class SquareTestCase(unittest.TestCase):
    def test_nul(self):
        res = perimeter(10)
        self.assertEqual(res, 40)
        # проверка с одним нулем
       
    def test_nuls(self):
        res = area(0)
        self.assertEqual(res, 0)
        # проверка с двумя нулями
       
    def test_minus(self):
        res = perimeter(-10)
        self.assertEqual(res, -40)
        # проверка с отрицательными числами
        
    def test_normal(self):
        res = area(5)
        self.assertEqual(res, 25)
        # нормальный ввод
    
    def test_drob(self):
        res = area(1.5)
        self.assertEqual(res, 2.25)
        # дробные числа
    