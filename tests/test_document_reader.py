from pathlib import Path

import pytest

from app.document_reader import read_documents


@pytest.fixture
def documents_file(tmp_path: Path) -> Path:

    file_path = tmp_path / "documents.txt"

    file_path.write_text(
        "研发文档001：实验室仪器维护记录\n"
        "研发文档002：研发文档归档规范\n"
        "研发文档003：实验记录表填写要求\n"
        "研发文档004：实验室设备台账\n"
        "\n"
        "   \n",
        encoding="utf-8"
    )

    return file_path


@pytest.mark.parametrize(
    ("keyword", "expected"),
    [
        (
            "实验室",
            [
                "研发文档001：实验室仪器维护记录",
                "研发文档004：实验室设备台账"
            ]
        ),
        (
            "设备",
            [
                "研发文档004：实验室设备台账"
            ]
        ),
        (
            "研发",
            [
                "研发文档001：实验室仪器维护记录",
                "研发文档002：研发文档归档规范",
                "研发文档003：实验记录表填写要求",
                "研发文档004：实验室设备台账"
            ]
        ),
        (
            "人工智能",
            []
        ),
        (
            "",
            [
                "研发文档001：实验室仪器维护记录",
                "研发文档002：研发文档归档规范",
                "研发文档003：实验记录表填写要求",
                "研发文档004：实验室设备台账"
            ]
        ),
        (
            "   实验室   ",
            [
                "研发文档001：实验室仪器维护记录",
                "研发文档004：实验室设备台账"
            ]
        ),
    ]
)
def test_read_documents_by_keyword(
    documents_file: Path,
    keyword: str,
    expected: list[str]
):

    result = list(
        read_documents(documents_file, keyword=keyword)
    )

    assert result == expected


def test_file_not_found(tmp_path: Path):

    file_path = tmp_path / "missing.txt"

    with pytest.raises(FileNotFoundError):

        list(read_documents(file_path))


def test_unicode_decode_error(tmp_path: Path):

    file_path = tmp_path / "invalid.txt"

    file_path.write_bytes(b"\xff\xfe\xfa")

    with pytest.raises(UnicodeDecodeError):

        list(read_documents(file_path))
