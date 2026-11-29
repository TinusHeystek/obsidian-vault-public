"""Validate Obsidian note links, properties, sources, and publication boundaries."""

import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

import yaml


CONTENT_FOLDERS = ("Maps", "Concepts", "Sources")
WIKI = re.compile(r"!?\[\[([^\]\n]+)\]\]")
MARKDOWN = re.compile(
    r"!?\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|((?:[^()\s]|\([^()\n]*\))+))\s*\)"
)


class UniqueLoader(yaml.SafeLoader):
    pass


def unique_mapping(loader, node):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if key in result:
            raise yaml.constructor.ConstructorError(
                None, None, f"duplicate property: {key}", key_node.start_mark
            )
        result[key] = loader.construct_object(value_node)
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def properties(text):
    header = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.DOTALL)
    if not header:
        raise ValueError("missing YAML properties")
    data = yaml.load(header[1], Loader=UniqueLoader)
    if not isinstance(data, dict):
        raise ValueError("YAML properties must be a mapping")
    return data


def visible(text):
    text = re.sub(r"(?ms)^[ ]{0,3}(`{3,}|~{3,})[^\n]*\n.*?^[ ]{0,3}\1[ \t]*$", "", text)
    return re.sub(r"`[^`\n]*`", "", text)


def validate(root, visibility):
    root = Path(root).resolve()
    errors = []
    notes = {root / "index.md"}
    for folder in CONTENT_FOLDERS:
        notes.update((root / folder).rglob("*.md"))
    files = [
        path for path in root.rglob("*")
        if path.is_file() and not any(part.startswith(".") for part in path.relative_to(root).parts)
    ]

    def fail(path, message):
        errors.append(f"{path.relative_to(root)}: {message}")

    def resolve(path, target, wiki=False):
        target = unquote(target.replace("\\|", "|").split("|", 1)[0].split("#", 1)[0])
        if not target:
            return path
        if not wiki:
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                if parsed.scheme == "file" or (visibility == "public" and parsed.scheme == "obsidian"):
                    fail(path, "local application/file URLs are not portable public references")
                return None
            candidates = [(path.parent / parsed.path).resolve()]
        else:
            candidates = [(root / target).resolve()]
            if not target.lower().endswith(".md"):
                candidates.append((root / (target + ".md")).resolve())
        if any(not candidate.is_relative_to(root) for candidate in candidates):
            fail(path, f"link leaves the vault: {target}")
            return None
        matches = [candidate for candidate in candidates if candidate.is_file()]
        if wiki and not matches and "/" not in target and "\\" not in target:
            matches = [item for item in files if item.name == target or item.stem == target]
        if len(matches) != 1:
            fail(path, f"{'ambiguous' if matches else 'broken'} link: {target}")
            return None
        resolved = matches[0].resolve()
        if not resolved.is_relative_to(root):
            fail(path, f"link leaves the vault: {target}")
            return None
        return resolved

    for path in sorted(notes):
        try:
            text = path.read_text(encoding="utf-8-sig")
            data = properties(text)
            if not isinstance(data.get("title"), str) or not data["title"].strip():
                fail(path, "title is required")
            for key in ("tags", "aliases"):
                if not isinstance(data.get(key), list):
                    fail(path, f"{key} must be a YAML list")
            if data.get("visibility") != visibility:
                fail(path, f"visibility must be {visibility}")
            if type(data.get("publish")) is not bool:
                fail(path, "publish must be a boolean")
            elif visibility == "private" and data["publish"]:
                fail(path, "private notes cannot request publication")
            if "Sources" in path.relative_to(root).parts:
                source_url = urlsplit(str(data.get("url", "")))
                if source_url.scheme not in {"https", "http"} or not source_url.hostname:
                    fail(path, "source record needs its original HTTP(S) url")
                if not data.get("accessed"):
                    fail(path, "source record needs an accessed date")
            body = visible(text)
            for target in WIKI.findall(body):
                resolve(path, target, wiki=True)
            for match in MARKDOWN.finditer(body):
                resolve(path, match[1] or match[2])
            if "Concepts" in path.relative_to(root).parts:
                if not re.search(r"\[\[Sources/|https?://", body):
                    fail(path, "concept needs a source reference")
        except (OSError, UnicodeError, ValueError, yaml.YAMLError) as exc:
            fail(path, str(exc))
    if visibility == "public":
        for path in (root / "Attachments").rglob("*"):
            if path.is_file() and path.suffix.lower() in {".txt", ".vtt", ".srt"}:
                fail(path, "raw transcripts must remain in a private vault")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--visibility", choices=("public", "private"), required=True)
    args = parser.parse_args()
    errors = validate(args.root, args.visibility)
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        return 1
    print(f"PASS: {args.visibility} Obsidian vault: {args.root.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
