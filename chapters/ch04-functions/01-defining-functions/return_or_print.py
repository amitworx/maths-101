"""Showing an answer isn't the same as giving it back."""


def double_and_show(n):
    print(n * 2)


def double(n):
    return n * 2


print(double(5) + 1)
answer = double_and_show(5)
print(answer)
