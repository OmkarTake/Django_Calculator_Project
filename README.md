# Django Calculator Project

A simple calculator web application built using **Python and Django** to perform basic arithmetic operations.

## Features
- Addition
- Subtraction
- Multiplication
- Division
- Decimal number support
- Input validation
- Division by zero handling

## Technologies Used
- Python
- Django 5.2
- HTML
- CSS
- SQLite

## Project Structure
```text
simple_calculator/
├── calculatorapp/
│   ├── templates/
│   │   └── home.html
│   ├── views.py
│   ├── urls.py
│   └── models.py
├── simple_calculator/
│   ├── settings.py
│   └── urls.py
└── manage.py
```

## Run Locally

```bash
pip install django==5.2
python manage.py migrate
python manage.py runserver
```

Open: http://127.0.0.1:8000/capp/home/

## Author

**Omkar Take**

[GitHub Profile](https://github.com/OmkarTake)
