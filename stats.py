'''
- 用 `input()` 一次输入 5 个整数（空格分隔），用 `.split()` 拆开，存进列表
- 用 for 循环**手写**求最大值、最小值、总和，再算平均值
- 打印三个结果
'''
raw = input("请输入5个整数，用空格分隔:").split()
numbers = []
for y in raw:
    numbers.append(int(y))
max_number = numbers[0]
for i in numbers:
    if i > max_number:
        max_number = i
min_number = numbers[0]
for i in numbers:
    if i < min_number:
        min_number = i
total = 0
for i in numbers:
    total += i
avg = total / 5
print(f'最大值为：{max_number}，最小值为：{min_number}，和为：{total}，平均值为：{avg}')
