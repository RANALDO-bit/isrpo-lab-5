import math, unittest


def area(r):
    '''принимает число r, возвращает число равное площади окружности с радиусом r'''
    return math.pi * r * r


def perimeter(r):
    '''принимает число r, возвращает число равное периметру окружности с радиусом r'''
    return 2 * math.pi * r

class CircleTestCase(unittest.TestCase):
    def test_nul(self):
        res = perimeter(0)
        self.assertEqual(res, 0)
        # проверка с одним нулем
       
    def test_norm(self):
        res = perimeter(3)
        self.assertEqual(res, 18.84955592153876)
        # проверка с двумя нулями
       
    def test_minus(self):
        res = area(3)
        self.assertEqual(res, 28.274333882308138)
        # проверка с отрицательными числами
        
    def test_normal(self):
        res = perimeter(2)
        self.assertEqual(res, 12.566370614359172)
        # нормальный ввод
        
print(area(3))