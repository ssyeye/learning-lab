'''
摄氏度转华氏度
根据半径计算圆的面积和周长
'''
def celsius_to_fahrenheit(c):
    f = c * 9 / 5 + 32
    return f


def circle_area(r):
    area = 3.14159 * r ** 2
    return area


def circle_perimeter(r):
    perimeter = 2 * 3.14159 * r
    return perimeter


if __name__ == '__main__':
    c = float(input("输入摄氏度："))
    fahrenheit = celsius_to_fahrenheit(c)
    print(f'摄氏度 {c} → 华氏度 {round(fahrenheit, 1)}')
    r = float(input('请输入圆的半径：'))
    area = circle_area(r)
    perimeter = circle_perimeter(r)
    print(f'圆的面积为：{round(area, 2)}，周长为：{round(perimeter, 2)}')
