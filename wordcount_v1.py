'''
`text = "the quick brown fox jumps over the lazy dog the fox the dog"`
- 用 `text.split()` 得到单词列表
- 用 dict 统计每个单词出现次数
- 打印每个单词和次数（顺序无所谓）
'''
text = "the quick brown fox jumps over the lazy dog the fox the dog"
words = text.split()
count = {}
for i in words:
    if i in count:
        count[i] = count[i] + 1
    else:
        count[i] = 1
for k,v in count.items():
    print(f'{k}:{v}')
