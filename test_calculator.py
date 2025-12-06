import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()
        print("Подготовка к тесту...")
    def test_add(self):
        print("Тестируем сложение...")
        self.assertEqual(self.calc.add(2, 3), 5)
        self.assertEqual(self.calc.add(-1, 1), 0)
        self.assertEqual(self.calc.add(0, 0), 0)
    def test_subtract(self):
        print("Тестируем вычитание...")
        self.assertEqual(self.calc.subtract(5, 3), 2)
        self.assertEqual(self.calc.subtract(0, 5), -5)
    def test_multiply(self):
        print("Тестируем умножение...")
        self.assertEqual(self.calc.multiply(3, 4), 12)
        self.assertEqual(self.calc.multiply(0, 100), 0)
    def test_divide(self):
        print("Тестируем деление...")
        self.assertEqual(self.calc.divide(10, 2), 5)
        self.assertEqual(self.calc.divide(5, 2), 2.5)
    def test_divide_by_zero(self):
        print("Тестируем деление на ноль...")
        self.assertEqual(self.calc.divide(10, 0), "Ошибка: деление на ноль!")
    def test_power(self):
        print("Тестируем возведение в степень...")
        self.assertEqual(self.calc.power(2, 3), 8)
        self.assertEqual(self.calc.power(5, 0), 1)
    def test_calculate_method(self):
        print("Тестируем основной метод calculate...")
        self.assertEqual(self.calc.calculate(10, 5, '+'), 15)
        self.assertEqual(self.calc.calculate(10, 5, '-'), 5)
        self.assertEqual(self.calc.calculate(10, 5, '*'), 50)
        self.assertEqual(self.calc.calculate(10, 5, '/'), 2)
        self.assertEqual(self.calc.calculate(2, 3, '^'), 8)
    def test_invalid_operation(self):
        print("Тестируем неизвестную операцию...")
        self.assertEqual(self.calc.calculate(10, 5, '&'), "Ошибка: неизвестная операция")
    def test_string_input(self):
        print("Тестируем ввод строк...")
        self.assertEqual(self.calc.add("abc", "def"), "Ошибка: введите числа!")
    def test_float_input(self):
        print("Тестируем дробные числа...")
        self.assertEqual(self.calc.add(2.5, 3.5), 6.0)
        self.assertEqual(self.calc.multiply(1.5, 2), 3.0)
    def tearDown(self):
        print("Тест завершен!\n")
def run_tests():
    print("=" * 50)
    print("ЗАПУСК ТЕСТОВ КАЛЬКУЛЯТОРА")
    print("=" * 50)

    test_suite = unittest.TestLoader().loadTestsFromTestCase(TestCalculator)
    test_runner = unittest.TextTestRunner(verbosity=2)
    result = test_runner.run(test_suite)

    print("=" * 50)
    print("ИТОГИ ТЕСТИРОВАНИЯ:")
    print(f"Всего тестов: {result.testsRun}")
    print(f"Провалено: {len(result.failures)}")
    print(f"Ошибок: {len(result.errors)}")

    if result.wasSuccessful():
        print("Все тесты пройдены успешно!")
    else:
        print("Есть проблемы с тестами")

    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()

    if success:
        print("\nПоздравляем! Калькулятор работает правильно!")
        print("Теперь можно запустить app.py и проверить веб-интерфейс")
    else:
        print("\n⚠Обнаружены ошибки. Необходимо исправить код калькулятора.")