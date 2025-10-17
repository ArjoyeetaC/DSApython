num_1= float (input('Enter number 1: '))
num_2= float (input('Enter number 2: '))

choice= input ('Enter what operation you would like to perform + - * /: ')

if choice=='+':
    print(f'We have added: {num_1+num_2}')
elif choice=='-':
    print(f'We have subtracted: {num_1-num_2}')
elif choice== '*':
    print(f'We have multiplied: {num_1*num_2}')
elif choice =='/':
    print(f'We have divided: {num_1/num_2}')
else:
    print('Invalid choice')