from pathlib import Path
import os
import socket
import sys
import xml.etree.ElementTree as ET

import pytest
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/socratic-paper-reader/scripts"))
from extract_pdf import extract
from render_map import save


@pytest.fixture(autouse=True)
def offline(tmp_path, monkeypatch):
    def deny(*args, **kwargs):
        pytest.fail("Unexpected network access")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(socket, "socket", deny)
    monkeypatch.setattr(socket, "getaddrinfo", deny)


def test_page_order_and_no_side_effects(tmp_path, capsys):
    pdf = PdfWriter()
    for text in ("Alpha", "Beta"):
        page = pdf.add_blank_page(300, 300)
        font = DictionaryObject({NameObject("/Type"): NameObject("/Font"),
                                 NameObject("/Subtype"): NameObject("/Type1"),
                                 NameObject("/BaseFont"): NameObject("/Helvetica")})
        page["/Resources"][NameObject("/Font")] = DictionaryObject({NameObject("/F"): font})
        stream = DecodedStreamObject()
        stream.set_data(f"BT /F 12 Tf 10 100 Td ({text}) Tj ET".encode())
        page[NameObject("/Contents")] = stream
    pdf.write("sample.pdf")
    original = Path("sample.pdf").read_bytes()
    assert extract("sample.pdf") == 0
    assert capsys.readouterr().out.splitlines() == [
        "--- PDF page 1 ---", "Alpha", "--- PDF page 2 ---", "Beta"]
    assert os.listdir() == ["sample.pdf"]
    assert Path("sample.pdf").read_bytes() == original


def test_no_text(capsys):
    pdf = PdfWriter()
    pdf.add_blank_page(300, 300)
    pdf.write("blank.pdf")
    assert extract("blank.pdf") == 2
    assert "OCR" in capsys.readouterr().err


@pytest.mark.parametrize("path", ["https://arxiv.org/pdf/1234.56789", "//host/a.pdf", r"\\host\a.pdf"])
def test_refuse_nonlocal(path):
    with pytest.raises(ValueError):
        extract(path)


def test_svg():
    folder = Path("socratic-notes/p")
    folder.mkdir(parents=True)
    (folder / "map.md").write_text(
        "# A & B\n## 问题\n- <script>\n## 方法\n- 中文\n## 结论\n- C\n## 卡点\n- why?", encoding="utf-8")
    result = save("p")
    assert result == folder.resolve() / "paper-map.svg"
    root = ET.parse(result).getroot()
    assert int(root.attrib["height"]) > int(root.attrib["width"]) == 1080
    assert not root.findall(".//{*}script")
    assert "Made with Nestudy Socratic Reader" in "".join(root.itertext())


@pytest.mark.parametrize("slug", ["../outside", "/other", "a/b", r"..\x"])
def test_no_escape(slug):
    with pytest.raises(ValueError):
        save(slug)


def test_reject_linked_target():
    folder = Path("socratic-notes/p")
    folder.mkdir(parents=True)
    original = Path("private")
    original.write_text("unchanged")
    os.link(original, folder / "paper-map.svg")
    with pytest.raises(ValueError):
        save("p")
    assert original.read_text() == "unchanged"


@pytest.mark.parametrize("slug", ["gw150914", "mixtral", "remote-audit"])
def test_examples_reproduce(slug):
    example = ROOT / "examples" / slug
    directory = Path("socratic-notes") / slug
    directory.mkdir(parents=True)
    (directory / "map.md").write_bytes((example / "map.md").read_bytes())
    assert save(slug).read_text("utf-8") == (example / "paper-map.svg").read_text("utf-8")
