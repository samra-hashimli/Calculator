def operations(op):
    if op == '+' or op == '-':
        return 1
    elif op == '*' or op == '/':
        return 2
    elif op == '**':
        return 3
    
    return 0


def infix_to_postfix(expression):
    number_list = [ ]
    operation_list = [ ]
    tokens = expression.replace("=", "").split()

    if len(tokens) < 3:
        print("Adam balasi kimi yaz. Get math oyren, davay")
        exit()
        
    for i in tokens:
        if i.lstrip("-").isdigit():
            number_list.append(i)
        else:
            while operation_list and operations(operation_list[-1]) >= operations(i):
                number_list.append(operation_list.pop())
            operation_list.append(i)

    while operation_list:
        number_list.append(operation_list.pop())
    
    return ' '.join(number_list)