'''
读文件 → `count_words(text)` → 打印结果。
'''
try:
    with open("sample.txt","r",encoding="utf-8")as f:
        text = f.read()
except FileNotFoundError:
    print("文件不存在")
    exit()
def count_words(text):
    words = text.split()
    count = {}
    for i in words:
        if i in count:
            count[i] = count[i] + 1
        else:
            count[i] = 1
    return count
end = count_words(text)
for k,v in end.items():
    print(f'{k}:{v}')