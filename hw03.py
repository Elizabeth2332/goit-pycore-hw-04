#!/usr/bin/env python
import sys
from pathlib import Path
from colorama import init, Fore, Style

init(autoreset=True)  # reset colors after each print

DIR_COLOR = Fore.CYAN + Style.BRIGHT
FILE_COLOR = Fore.GREEN
ERROR_COLOR = Fore.RED + Style.BRIGHT
MUTED = Style.DIM

def usage() -> None:
    print(f"Usage: python {Path(__file__).name} <directory_path>")

def validate_path(raw: str) -> Path:
    p = Path(raw).expanduser().resolve()
    if not p.exists():
        print(ERROR_COLOR + f"Error: path does not exist: {p}")
        sys.exit(1)
    if not p.is_dir():
        print(ERROR_COLOR + f"Error: path is not a directory: {p}")
        sys.exit(1)
    return p

def iter_children_sorted(p: Path):
    # Dirs first (alpha), then files (alpha)
    dirs = sorted([c for c in p.iterdir() if c.is_dir()], key=lambda x: x.name.lower())
    files = sorted([c for c in p.iterdir() if c.is_file()], key=lambda x: x.name.lower())
    return dirs + files

def print_tree(root: Path, prefix: str = "") -> None:
    try:
        children = iter_children_sorted(root)
    except PermissionError:
        print(prefix + MUTED + "└── [permission denied]")
        return

    total = len(children)
    for idx, child in enumerate(children):
        connector = "└── " if idx == total - 1 else "├── "
        if child.is_dir():
            print(prefix + connector + f"{DIR_COLOR}{child.name}/")
            extension = "    " if idx == total - 1 else "│   "
            print_tree(child, prefix + extension)
        else:
            print(prefix + connector + f"{FILE_COLOR}{child.name}")

def main(argv):
    if len(argv) != 2:
        usage()
        sys.exit(1)

    target = validate_path(argv[1])
    # Print the root as the first line
    print(f"{DIR_COLOR}{target.name}/")
    print_tree(target)

if __name__ == "__main__":
    main(sys.argv)
