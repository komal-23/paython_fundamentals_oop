def employee_details(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

employee_details(
    "Amit",
    25,
    city="Pune",
    salary=50000
)

# Positional arguments: ('Amit', 25)
# Keyword arguments: {'city': 'Pune', 'salary': 50000}