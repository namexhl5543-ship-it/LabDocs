from pathlib import Path
from app.document_reader import read_documents
from app.utils.timer import timer
BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENT_PATH = BASE_DIR / "data" / "documents.txt"
while True:
    def main():
        keyword=input("请输入关键词：").strip()
        process_documents(keyword)
    @timer
    def process_documents(keyword: str):
        count = 0
        total_chars=0
        print("LabDocs 文档处理系统启动")
        print("-" * 40)
        try:
            for document in read_documents(DOCUMENT_PATH,keyword=keyword):
                count += 1
                total_chars+=len(document)
                print(f"[文档 {count}] {document}")
            print("-" * 40)
            print(f"处理完成，共读取 {count} 条文档")
            print(f"所有文档总字符数：{total_chars}")
        except FileNotFoundError:
            print(f"错误：文档不存在,路径：{DOCUMENT_PATH}")
        except PermissionError:
            print(f"错误: 没有文件访问权限,路径：{DOCUMENT_PATH}")
        except UnicodeDecodeError:
            print(f"错误:文件编码解析失败,路径:{DOCUMENT_PATH}")
    if __name__ == "__main__":
        main()
