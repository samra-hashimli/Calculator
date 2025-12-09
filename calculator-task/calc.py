from profix import infix_to_postfix

def calc_postfix(expression):
    number_list = [ ]

    for token in expression.split():
        if token.lstrip("-").isdigit():
            number_list.append(int(token))
        else:
            b = number_list.pop()
            a = number_list.pop()

            if token == '+':
                number_list.append(a + b)
            elif token == '-':
                number_list.append(a - b)
            elif token == '*':
                number_list.append(a * b)
            elif token == '/':
                if b == 0:
                    print("Division by zero is not possible")
                    exit()
            elif token == '**':
                number_list.append(pow(a, b))

    return number_list.pop()


user_input = input("Enter operation: ")
postfix_exp = infix_to_postfix(user_input)
result = calc_postfix(postfix_exp)

if "=" in user_input:
    print(f"{user_input} {result}")
else:
    print(f"{user_input} = {result}")



