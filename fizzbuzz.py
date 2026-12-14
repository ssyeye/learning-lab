'''
打印 1–100，规则：
- 3 的倍数 → 打印 Fizz
- 5 的倍数 → 打印 Buzz
- 同时是两者倍数 → 打印 FizzBuzz
- 其余 → 打印数字本身
'''
for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
