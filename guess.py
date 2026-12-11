'''
规格：
- 答案写死 `42`
- 最多 3 次机会，每次让用户输入一个整数
- 每次判断并输出三种之一：`大了` / `小了` / `猜对了`
- 猜对立即结束；3 次用完打印 `游戏结束，答案是 42`
'''
answer = 42
times = 0
while times < 3:
    guess_number = int(input("请输入猜测的数字："))
    if guess_number == answer:
        print("猜对了")
        break
    elif guess_number > answer:
        print("大了")
    else:
        print("小了")
    times += 1
if times == 3:
    print("游戏结束，答案是42")
