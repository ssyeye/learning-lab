'''
目标：新开终端，输入 python wordcount.py sample.txt，输出词频 Top 10。
规格分四段：
1. 拿命令行参数
2. 读文件
3. 按词频排序（新语法，直接用，本周不要求推导）：
4. 打印前 10，编号格式 1. code   9。
'''
import sys

filename = sys.argv[1]
try:
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()
except FileNotFoundError:
    print("文件不存在")
    exit(1)


def count_words(text):
    words = text.split()
    count = {}
    for i in words:
        if i in count:
            count[i] = count[i] + 1
        else:
            count[i] = 1
    return count


counts = count_words(text)
items = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
for i, (word, count) in enumerate(items[:10], start=1):
    print(f"{i:>2}. {word:<12} {count}")
