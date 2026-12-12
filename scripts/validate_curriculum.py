"""Validate local Markdown links and mdBook admonitions in the curriculum."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "my-book" / "src"
ALLOWED_ADMONITIONS = {"NOTE", "TIP", "IMPORTANT", "WARNING", "CAUTION"}
LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
ADMONITION_PATTERN = re.compile(r"^> \[!([A-Z]+)\]\s*$")
ANY_ADMONITION_PATTERN = re.compile(r"^> \[!([A-Za-z]+)\]")
LESSON_PATTERN = re.compile(r"^\d{2}-.*\.md$")


def without_fenced_code(text):
    """Return Markdown with fenced code blocks removed before link scanning."""
    kept = []
    fence_char = None
    fence_size = 0

    for line in text.splitlines():
        match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if match:
            token = match.group(1)
            if fence_char is None:
                fence_char = token[0]
                fence_size = len(token)
            elif token[0] == fence_char and len(token) >= fence_size:
                fence_char = None
                fence_size = 0
            continue
        if fence_char is None:
            kept.append(line)

    return "\n".join(kept)


def check_links(path, text, errors):
    for match in LINK_PATTERN.finditer(without_fenced_code(text)):
        target = match.group(1).strip().split(maxsplit=1)[0].strip("<>")
        parsed = urlsplit(target)

        if parsed.scheme or target.startswith("//"):
            continue

        relative_path = unquote(parsed.path)
        if not relative_path:
            continue

        if relative_path.startswith("/"):
            destination = SOURCE / relative_path.lstrip("/")
        else:
            destination = path.parent / relative_path

        if not destination.is_file():
            errors.append(
                f"{path.relative_to(ROOT)}: broken local link target {target!r}"
            )


def check_admonitions(path, text, errors):
    lines = text.splitlines()
    count = 0

    for index, line in enumerate(lines):
        any_match = ANY_ADMONITION_PATTERN.match(line)
        if not any_match:
            continue

        kind = any_match.group(1)
        if kind not in ALLOWED_ADMONITIONS:
            errors.append(
                f"{path.relative_to(ROOT)}:{index + 1}: unsupported admonition {kind!r}"
            )
            continue

        marker = ADMONITION_PATTERN.match(line)
        if not marker:
            errors.append(
                f"{path.relative_to(ROOT)}:{index + 1}: malformed admonition marker"
            )
            continue

        count += 1
        body = []
        cursor = index + 1
        while cursor < len(lines) and lines[cursor].startswith(">"):
            body.append(lines[cursor][1:].strip())
            cursor += 1

        if not any(body):
            errors.append(
                f"{path.relative_to(ROOT)}:{index + 1}: admonition has no quoted body"
            )

    if LESSON_PATTERN.match(path.name):
        if count == 0:
            errors.append(
                f"{path.relative_to(ROOT)}: lesson needs at least one purposeful admonition"
            )
        if count > 3:
            errors.append(
                f"{path.relative_to(ROOT)}: {count} admonitions may be excessive; review for necessity"
            )
        if not any(section in text for section in ("## Save as evidence", "## Independent practice and submission")):
            errors.append(
                f"{path.relative_to(ROOT)}: lesson is missing its student evidence-saving step"
            )


def main():
    errors = []
    markdown_files = sorted(SOURCE.rglob("*.md"))

    if not markdown_files:
        print(f"No Markdown files found under {SOURCE}", file=sys.stderr)
        return 1

    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        check_links(path, text, errors)
        check_admonitions(path, text, errors)

    if errors:
        print("Curriculum validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        f"Curriculum validation passed: checked {len(markdown_files)} Markdown files, "
        "local link targets, admonition syntax, and lesson evidence sections."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
