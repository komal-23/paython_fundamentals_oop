a = float(input('Enter 1st number:'));
b = float(input('Enter 2nd number:'));
operation = input('which operation you want to perform(+,-,*,/,%,**):');
if operation == '+':
    result = a + b;
elif operation == '-':
    result = a - b;
elif operation == '*':
    result = a*b;
elif operation == '/':
    result = a/b;
elif operation == '%':
    result = a%b;
elif operation == '**':
    result = a**b;
else:
    result = 'Invalid Operation';

print('Result: ' + str(result));