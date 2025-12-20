import json
from pathlib import Path


def extract_books_from_json(json_file_path):
    """
    从JSON文件中提取所有不同的书籍名称

    Args:
        json_file_path (str): JSON文件的路径

    Returns:
        list: 包含所有不同书籍名称的列表
    """
    # 检查文件是否存在
    if not Path(json_file_path).exists():
        print(f"错误: 文件 {json_file_path} 不存在")
        return []

    try:
        # 读取JSON文件
        with open(json_file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)

        # 提取所有书籍名称
        books = set()  # 使用集合避免重复
        if isinstance(data, list):
            # 如果根元素是数组
            for item in data:
                if 'book' in item:
                    books.add(item['book'])
        elif isinstance(data, dict):
            # 如果根元素是字典
            for key, value in data.items():
                if isinstance(value, list):
                    for item in value:
                        if isinstance(item, dict) and 'book' in item:
                            books.add(item['book'])
                elif isinstance(value, dict) and 'book' in value:
                    books.add(value['book'])

        # 转换为排序后的列表
        return sorted(list(books))

    except json.JSONDecodeError as e:
        print(f"错误: JSON解析失败 - {e}")
        return []
    except Exception as e:
        print(f"错误: {e}")
        return []


def main():
    # JSON文件路径
    json_file_path = r"E:\Git\CoSER\data\test\test_set.json"

    # 提取书籍名称
    books = extract_books_from_json(json_file_path)

    # 输出结果
    if books:
        print("找到以下书籍:")
        for i, book in enumerate(books, 1):
            print(f"{i}. {book}")
    else:
        print("未找到任何书籍信息")


if __name__ == "__main__":
    main()
