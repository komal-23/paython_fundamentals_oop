subjects = {}
sub1 = input('Enter Physics marks: ')
sub2 = input('Enter Chemistry marks: ')
sub3 = input('Enter Maths marks: ')

# below are also working fine
# subjects['Physics'] =sub1
# subjects['Chemistry'] =sub2
# subjects['Maths'] =sub3

subjects.update({
    'Physics': sub1,
    'Chemistry': sub2,
    'Maths': sub3
})

print(subjects)