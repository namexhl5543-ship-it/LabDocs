from pathlib import Path

import pytest

from app.document_reader import read_documents


def test_read_documents_filters_by_keyword(tmp_path):

    file_path = tmp_path / "documents.txt"

    file_path.write_text(
        "研发文档001：实验室仪器维护记录\n"
        "研发文档002：研发文档归档规范\n"
        "研发文档003：实验记录表填写要求\n"
        "研发文档004：实验室设备台账\n",
        encoding="utf-8"
    )

    result = list(
        read_documents(file_path, keyword="实验室")
    )

    assert result == [
        "研发文档001：实验室仪器维护记录",
        "研发文档004：实验室设备台账"
    ]
def test_empty_keyword_returns_all_documents(tmp_path):

    file_path = tmp_path / "documents.txt"

    file_path.write_text(
        "研发文档001\n"
        "\n"
        "研发文档002\n"
        "   \n"
        "研发文档003\n",
        encoding="utf-8"
    )

    result = list(
        read_documents(file_path, keyword="")
    )

    assert result == [
        "研发文档001",
        "研发文档002",
        "研发文档003"
    ]
def test_no_matching_documents(tmp_path):

    file_path = tmp_path / "documents.txt"

    file_path.write_text(
        "研发文档001：实验室仪器维护记录\n"
        "研发文档002：研发文档归档规范\n",
        encoding="utf-8"
    )

    result = list(
        read_documents(file_path, keyword="人工智能")
    )

    assert result == []
def test_file_not_found(tmp_path):

    file_path = tmp_path / "missing.txt"

    with pytest.raises(FileNotFoundError):

        list(read_documents(file_path))
def test_unicode_decode_error(tmp_path):

    file_path = tmp_path / "invalid.txt"

    file_path.write_bytes(b"\xff\xfe\xfa")

    with pytest.raises(UnicodeDecodeError):

        list(read_documents(file_path))
