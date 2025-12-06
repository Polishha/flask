class Calculator:
    def add(self, a, b):
        try:
            return float(a) + float(b)
        except ValueError:
            return "Ошибка: введите числа!"
    def subtract(self, a, b):
        try:
            return float(a) - float(b)
        except ValueError:
            return "Ошибка: введите числа!"
    def multiply(self, a, b):
        try:
            return float(a) * float(b)
        except ValueError:
            return "Ошибка: введите числа!"
    def divide(self, a, b):
        try:
            a = float(a)
            b = float(b)
            if b == 0:
                return "Ошибка: деление на ноль!"
            return a / b
        except ValueError:
            return "Ошибка: введите числа!"
    def power(self, a, b):
        try:
            return float(a) ** float(b)
        except ValueError:
            return "Ошибка: введите числа!"
    def calculate(self, a, b, operation):
        operations = {
            '+': self.add,
            '-': self.subtract,
            '*': self.multiply,
            '/': self.divide,
            '^': self.power
        }
        if operation in operations:
            return operations[operation](a, b)
        else:
            return "Ошибка: неизвестная операция"