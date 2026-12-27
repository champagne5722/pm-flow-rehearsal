"""擋下「文件連結失效」：每個 .md 裡的相對連結都要指到存在的檔案。"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def broken_links(root):
    found = []
    for doc in root.rglob("*.md"):
        for target in re.findall(r"\]\(([^)#?\s]+)", re.sub(r"```.*?```|`[^`]*`", "", doc.read_text(encoding="utf-8"), flags=re.S)):
            if "://" not in target and not (doc.parent / target).exists():
                found.append(f"{doc.relative_to(root)}: {target}")
    return found


class DocLinks(unittest.TestCase):
    def test_links_exist(self):
        self.assertEqual(broken_links(ROOT), [])


if __name__ == "__main__":
    unittest.main()
