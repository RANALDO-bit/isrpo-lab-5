import unittest

def area(a, b):
    '''принимает два числа a, b = сторонам прямоугольника, возвращает площадь прямоугольника'''
    return a * b


def perimeter(a, b):
    '''принимает два числа a, b = сторонам прямоугольника, возвращает периметр прямоугольника'''
    return (a + b) * 2

class RectangleTestCase(unittest.TestCase):
    def test_nul(self):
        res = area(10, 0)
        self.assertEqual(res, 0)
        # проверка с одним нулем
       
    def test_nuls(self):
        res = area(0, 0)
        self.assertEqual(res, 0)
        # проверка с двумя нулями
       
    def test_minus(self):
        res = area(-10, 10)
        self.assertEqual(res, -100)
        # проверка с отрицательными числами
        
    def test_normal(self):
        res = area(5, 4)
        self.assertEqual(res, 20)
        # нормальный ввод
    
    def test_drob(self):
        res = area(1.5, 2.5)
        self.assertEqual(res, 3.75)
        # дробные числа
    