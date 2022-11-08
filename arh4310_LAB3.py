import os


# Alyssa Hammonds
# 1001744310
# 11/7/2022
# Windows

# Create Stack to be able to use push and pop
class Stack:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def push(self, items):
        self.items.append(items)

    def pop(self):
        return self.items.pop()


def calculate(operator, operand1, operand2):
    if operator == "+":
        return operand1 + operand2
    elif operator == "-":
        return operand1 - operand2
    elif operator == "*":
        return operand1 * operand2
    elif operator == "/":
        return operand1 / operand2


def RPNcalc(line):
    stack = Stack()
    operators = ["+", "-", "*", "/"]
    line = line.strip()  # remove \n from each line
    tokens = line.split(" ")

    for token in tokens:
        if token in operators:  # if operator
            op2 = stack.pop()
            op1 = stack.pop()
            res = calculate(token, op1, op2)
            stack.push(res)
        else:  # if operand / number
            stack.push(float(token))  # float for division

    return stack.pop()



# open text file and call function
# find absolute path
path = os.path.abspath("input_RPN.txt")
inputFile = open(path, "r")

# call calculator for each line
for line in inputFile:
    print(RPNcalc(line))
