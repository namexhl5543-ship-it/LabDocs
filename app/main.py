from pathlib import Path

from app.document_reader import read_documents
from app.utils.timer import timer


BASE_DIR = Path(__file__).resolve().parent.parent

DOCUMENT_PATH = BASE_DIR / "data" / "documents.txt"


@timer
def main():

    count = 0

    print("LabDocs 文档处理系统启动")
    print("-" * 40)

    try:

        for document in read_documents(DOCUMENT_PATH):

            count += 1

            print(f"[文档 {count}] {document}")

        print("-" * 40)
        print(f"处理完成，共读取 {count} 条文档")

    except FileNotFoundError:

        print(f"错误：文档不存在，路径：{DOCUMENT_PATH}")


if __name__ == "__main__":
    main()
