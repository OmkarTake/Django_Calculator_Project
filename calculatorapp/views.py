from django.shortcuts import render

def home(request):
    return render(request, 'home.html', {
        "num1": "",
        "num2": "",
        "answer": None
    })

from django.shortcuts import render

def calculate(request):

    num1 = request.GET.get("num1", "")
    num2 = request.GET.get("num2", "")
    operation = request.GET.get("operation")

    answer = None
    error = None

    if num1 and num2 and operation:

        try:
            n1 = float(num1)
            n2 = float(num2)

            if operation == "add":
                answer = n1 + n2

            elif operation == "subtract":
                answer = n1 - n2

            elif operation == "multiply":
                answer = n1 * n2

            elif operation == "divide":
                if n2 != 0:
                    answer = n1 / n2
                else:
                    error = "Cannot divide by zero!"

            else:
                error = "Invalid operation!"

        except ValueError:
            error = "Please enter valid numbers!"

    return render(request, "home.html", {
        "num1": num1,
        "num2": num2,
        "answer": answer,
        "error": error
    })
