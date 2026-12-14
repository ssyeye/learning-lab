'''
目标：新开终端，输入 python wordcount.py sample.txt，输出词频 Top 10。
新建 wordcount.py 文件（不是在 v2 上改），把 count_words 函数复制过去复用。
规格分四段：
1. 拿命令行参数
import sys
filename = sys.argv[1]
sys.argv 是命令行参数的列表：[0] 是脚本名自己，[1] 是你输入的文件名。以后跑 python wordcount.py sample.txt 时，filename 就等于 "sample.txt"。
2. 读文件 → count_words()——把 v2 的读文件逻辑搬过来，唯一变化：文件名从写死的 "sample.txt" 换成变量 filename。
3. 按词频排序（新语法，直接用，本周不要求推导）：
items = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
读法：counts.items() 变成 [(词, 次数), ...] 的列表 → key=lambda kv: kv[1] 表示按每组第 2 个元素（次数）排序 → reverse=True 从大到小。
4. 打印前 10，编号格式 1. code   9。两个提示：
- items[:10] 是切片，取列表前 10 个
- 编号用 enumerate，也是一行新语法，直接用：
for i, (word, count) in enumerate(items[:10], start=1):
    print(f"{i:>2}. {word:<12} {count}")
（i:>2 右对齐两位、word:<12 左对齐十二位，就是对齐用的）
收尾三件事
1. README 加一节 wordcount.py 用法
2. git add . → git commit -m "feat: wordcount CLI tool" → git push
3. 写 notes/week1.md（100–200 字）：做了什么 / 卡在哪 / 怎么解决的 / 下周想做什么。里面回答任务卡的两道思考题：大小写和标点——现在是设计判断题，想明白了改代码，想不明白就写想法
写完说一声，我来跑验收。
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
