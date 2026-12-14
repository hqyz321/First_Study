'''
Date: 2026-11-11 11:36:43
Editors: lovemefan
LastEditTime: 2026-11-18 12:34:58
'''

# import random
# print(random.random())
# print(random.randint(1,10))
# print(random.choice('abcdefg'))
# print(random.uniform(1,10))

# #随机生成6位验证码
# from random import randint
# for i in range(1,7):
#     print(randint(0,9),end="")
# print()

# n=randint(1,999999)
# print("{:06d}".format(n))

# #随机生成6位验证码,大小写,字母和数字
# from random import randint,choice
# for i in range(1,7):
#     print(choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'),end="")
# print()



#词云图
import jieba
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# 1. 准备文本数据
#CodeGeex
file_path = 'input.txt'     # 请将你的txt文件放在与此代码相同的目录下，并命名为 input.txt

try:
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read()
except FileNotFoundError:
    print(f"错误：找不到文件 '{file_path}'，请检查文件路径。")
    exit() # 如果找不到文件，退出程序

# 2. 中文分词
# jieba 会将整段话切成一个个词，并用空格隔开（因为 wordcloud 默认靠空格分词）
words = jieba.cut(text)
words_str = " ".join(words)

# 3. 设置词云参数并生成
# 注意：font_path 必须修改为你电脑上实际存在的字体路径！
wc = WordCloud(
    font_path="C:\Windows\Fonts\微软雅黑\msyh.ttc",  # Windows 黑体路径 (Mac用户请改为 "/System/Library/Fonts/PingFang.ttc")
    background_color="white",                 # 背景颜色设置为白色
    width=800,                                # 图片宽度
    height=600,                               # 图片高度
    max_words=200,                            # 最多显示的词数
    colormap="viridis"                        # 字体颜色主题，可换成 "Blues", "Reds" 等
)

# 传入分好词的文本，生成词云
wordcloud = wc.generate(words_str)

# 4. 显示词云图
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")  # 隐藏坐标轴
plt.show()

# 5. 保存词云图到本地
wordcloud.to_file("my_first_wordcloud.png")
print("词云图已保存为 my_first_wordcloud.png")

# 将路径替换为你想要保存的实际路径，注意加上 r 前缀防止转义字符报错
save_path = r"E:\词云图\pictures\my_first_wordcloud.png"
wordcloud.to_file(save_path)
print(f"词云图已保存为 {save_path}")


