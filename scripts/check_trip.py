"""Read-only checks for explicitly selected trip folders. Python 3.10+."""
import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r'!?\[[^\]]*\]\((?:<([^>]+)>|([^()\s]+))(?:\s+"[^"]*")?\)')


def check(folder: Path):
    if folder.is_symlink() or not folder.is_dir():
        yield f"Invalid trip directory: {folder}"
        return
    root = folder.resolve()
    if not (root / "README.md").is_file():
        yield "Missing README.md"
    for item in sorted(root.rglob("*")):
        rel = item.relative_to(root)
        if item.is_symlink():
            yield f"Review symlink: {rel}"
            continue
        if not item.is_file() or item.suffix.lower() != ".md":
            continue
        if item.name.lower() == "readme.md" and str(rel) != "README.md":
            yield f"Extra README: {rel}"
        fence = ""
        for n, line in enumerate(item.read_text(encoding="utf-8").splitlines(), 1):
            marker = line.lstrip()[:3]
            if marker in ("~~~", "```") and (not fence or marker == fence):
                fence = "" if fence else marker
                continue
            if fence:
                continue
            for match in LINK.finditer(re.sub(r"`[^`]*`", "", line)):
                url = urlsplit(match[1] or match[2])
                if url.scheme or url.netloc or not url.path:
                    continue
                dest = (item.parent / unquote(url.path)).resolve()
                if not dest.is_relative_to(root):
                    yield f"{rel}:{n} Outside trip: {url.path}"
                elif not dest.exists():
                    yield f"{rel}:{n} Missing target: {url.path}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trips", type=Path, nargs="+")
    failed = False
    for folder in parser.parse_args().trips:
        try:
            for problem in check(folder):
                failed = True
                print(folder, problem)
        except (OSError, ValueError, RuntimeError) as exc:
            failed = True
            print(folder, exc)
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
