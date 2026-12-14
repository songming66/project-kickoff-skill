"""Preview or create missing project documents without overwriting existing work."""

import argparse
import os
from pathlib import Path


ASSETS = Path(__file__).resolve().parents[1] / "assets"
DOCUMENTS = ("PRD.md", "ARCHITECTURE.md", "STATUS.md")


def initialize(project: Path, write: bool) -> None:
    root = project.expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError("目标必须是已有项目目录")
    docs = root / "docs"
    if docs.is_symlink() or docs.resolve() != docs:
        raise ValueError("docs 指向其他位置，请手动选择文档目录")
    if docs.exists() and not docs.is_dir():
        raise ValueError("docs 已存在且不是目录")

    pending = {}
    for name in DOCUMENTS:
        path = docs / name
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise ValueError(f"目标不是普通文件，请先检查 {path}")
        if os.path.lexists(path):
            print(f"保留 {path}")
        else:
            pending[path] = (ASSETS / name).read_bytes()

    if not write:
        for path in pending:
            print(f"预览 {path}")
        return

    docs.mkdir(exist_ok=True)
    for path, content in pending.items():
        with path.open("xb") as stream:
            stream.write(content)
        print(f"创建 {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="已有项目的根目录")
    parser.add_argument("--write", action="store_true", help="创建 docs 下缺少的模板")
    args = parser.parse_args()
    try:
        initialize(args.project, args.write)
    except (OSError, RuntimeError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
