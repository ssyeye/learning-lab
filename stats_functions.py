'''
输入5个数，找出最小值，最大值，总和，平均数
'''
def max_of(numbers):
    max_number = numbers[0]
    for i in numbers:
        if i > max_number:
            max_number = i
    return max_number


def min_of(numbers):
    min_number = numbers[0]
    for i in numbers:
        if i < min_number:
            min_number = i
    return min_number


def sum_of(numbers):
    total = 0
    for i in numbers:
        total += i
    return total


def average(numbers):
    avg = sum_of(numbers) / len(numbers)
    return avg


if __name__ == '__main__':
    raw = input("请输入5个整数，用空格分隔:").split()
    numbers = []
    for y in raw:
        numbers.append(int(y))
    max_number = max_of(numbers)
    min_number = min_of(numbers)
    total = sum_of(numbers)
    avg = average(numbers)
    print(f'最大值为：{max_number}，最小值为：{min_number}，和为：{total}，平均值为：{avg}')
