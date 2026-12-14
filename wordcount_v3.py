'''
统计文件中最高频的10个单词
'''
import sys
import string


def count_words(text):
    words = text.split()
    count = {}
    for i in words:
        if i in count:
            count[i] = count[i] + 1
        else:
            count[i] = 1
    return count


if __name__ == '__main__':
    filename = sys.argv[1]
    try:
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()
            text = text.lower()
            punct = string.punctuation.replace("'", "").replace("-", "")
            text = text.translate(str.maketrans('', '', punct))
    except FileNotFoundError:
        print("文件不存在")
        exit(1)
    counts = count_words(text)
    items = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    for i, (word, count) in enumerate(items[:10], start=1):
        print(f"{i:>2}. {word:<12} {count}")
