import nltk
path = 'E:\\anaconda3\\envs\\DREAM\\nltk_data'
nltk.download('punkt_tab', download_dir=path)

# 指定 NLTK 数据目录
nltk.data.path.append(path)
# 测试分词功能
from nltk.tokenize import word_tokenize

print(word_tokenize("Hello, world!"))