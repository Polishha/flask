from flask import Flask, render_template, request
from calculator import Calculator
app = Flask(__name__)
calc = Calculator()
@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        try:
            num1 = request.form.get('num1', '')
            num2 = request.form.get('num2', '')
            operation = request.form.get('operation', '+')
            result = calc.calculate(num1, num2, operation)
            if isinstance(result, (int, float)):
                result = round(result, 4)
        except Exception as e:
            result = f"Ошибка: {str(e)}"
    return render_template('index.html', result=result)
@app.route('/about')
def about():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>О проекте</title>
        <style>
            body { font-family: Arial; max-width: 800px; margin: 40px auto; padding: 20px; }
            h1 { color: #333; }
            .back-link { margin-top: 20px; display: block; }
        </style>
    </head>
    <body>
        <h1>О проекте "Калькулятор"</h1>
        <p><strong>Автор:</strong> Петров Иван, студент 1 курса</p>
        <p><strong>Группа:</strong> ПИ-101</p>
        <p><strong>Описание:</strong> Это мой первый веб-проект на Python с использованием Flask.</p>
        <p>Проект включает в себя:</p>
        <ul>
            <li>Веб-интерфейс калькулятора</li>
            <li>5 математических операций</li>
            <li>Обработку ошибок</li>
            <li>Модульные тесты</li>
        </ul>
        <a href="/" class="back-link">← Вернуться к калькулятору</a>
    </body>
    </html>
    """

if __name__ == '__main__':
    print("Запуск калькулятора...")
    print("Откройте браузер и перейдите по адресу: http://localhost:5000")
    app.run(debug=True)