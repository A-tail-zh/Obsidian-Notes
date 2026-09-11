# mmap2md.py — MindManager 导出的 OPML 转 Markdown
# 用法: python mmap2md.py 地图.opml > 地图.md    自检: python mmap2md.py --demo
import sys
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding="utf-8")  # Windows 重定向时避免 GBK 乱码

def walk(node, depth):
    text = node.get("text", "").strip()
    if text:
        if depth <= 6:
            print("#" * depth + " " + text)
        else:
            print("  " * (depth - 6) + "- " + text)
        note = node.get("_note", "").strip()
        if note:
            print("> " + note.replace("\n", "\n> "))
        print()
    for child in node.findall("outline"):
        walk(child, depth + 1)

DEMO = '<opml><body><outline text="主题"><outline text="子题" _note="注"/></outline></body></opml>'

if "--demo" in sys.argv:
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        walk(next(ET.parse(io.BytesIO(DEMO.encode())).iter("outline")), 1)
    assert "# 主题" in buf.getvalue() and "> 注" in buf.getvalue()
    print("self-check OK")
    sys.exit()

if len(sys.argv) < 2:
    print(__doc__)
    sys.exit(1)

walk(next(ET.parse(sys.argv[1]).iter("outline")), 1)
