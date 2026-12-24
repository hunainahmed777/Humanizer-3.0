"""Compare two UTF-8 drafts locally. Report literal differences for human review."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

NUMBER = r"(?<!\w)[+−-]?\d+(?:[,.]\d+)*(?:[eE][+-]?\d+)?(?:%|‰)?"
PATTERNS = {
    "number": NUMBER,
    "quantity": NUMBER + r"\s*(?:ns|μs|µs|ms|s|sec|min|h|B|kB|KB|MB|GB|TB|KiB|MiB|GiB|Hz|kHz|MHz|GHz|km/h|m/s|mph|km|m|cm|mm|kg|g|mg|°C|°F|USD|PKR)\b",
    "citation": r"\[\d+(?:\s*[,–;\-]\s*\d+)*\]|\[@[^\]\n]+\]",
    "link": r"https?://[^\s<>\]\)\x22]+",
    "placeholder": r"\$?\{\{?\s*[\w.:-]+\s*\}\}?|%(?:\([\w.]+\)|\d+\$)?[sdif]",
    "code": r"```[\s\S]*?```|`[^`\n]+`",
    "quotation": r"“[^”\n]+”|\x22[^\x22\n]+\x22",
}

def compare(a, b, field, issues):
    for label, pattern in PATTERNS.items():
        def extract(s):
            return Counter(x.rstrip('.,;!?') if label == "link" else x
                           for x in re.findall(pattern, s))
        old, new = extract(a), extract(b)
        if old != new:
            issues.append([field, label, dict(old-new), dict(new-old)])

def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate JSON key " + key)
        obj[key] = value
    return obj

def invalid_constant(value):
    raise ValueError("invalid JSON constant " + value)

def leaves(value, path=()):
    if isinstance(value, dict):
        yield path, ("object", sorted(value))
        for k, v in value.items():
            yield from leaves(v, path+(k,))
    elif isinstance(value, list):
        yield path, ("array", len(value))
        for i, v in enumerate(value):
            yield from leaves(v, path+(i,))
    else:
        yield path, (type(value).__name__, value)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("original", type=Path)
    p.add_argument("revision", type=Path)
    p.add_argument("--max-words", type=int, help="Whitespace count in the revised draft")
    p.add_argument("--max-chars", type=int, help="Unicode code points including spaces and newlines")
    p.add_argument("--keep", action="append", default=[], help="Require the same nonzero literal count")
    p.add_argument("--json", action="store_true", help="Check structure and compare each string at its own path")
    p.add_argument("--edit-field", action="append", default=[],
                   help="Only allow changes to these JSON string paths, e.g. /items/0/title")
    args = p.parse_args()
    if args.edit_field and not args.json:
        p.error("--edit-field requires --json")
    a, b = [f.read_text(encoding="utf-8") for f in (args.original, args.revision)]
    issues = []
    if args.json:
        def parse(s):
            return dict(leaves(json.loads(s, object_pairs_hook=unique, parse_constant=invalid_constant)))
        old, new = parse(a), parse(b)
        def pointer(path):
            return "".join("/" + str(k).replace("~", "~0").replace("/", "~1") for k in path)
        allowed = set(args.edit_field)
        strings = {pointer(path) for path, data in old.items() if data[0] == "str"}
        for invalid in sorted(allowed - strings):
            issues.append([invalid, "unknown or non-string field"])
        for path in sorted(old.keys() | new.keys(), key=repr):
            x, y = old.get(path), new.get(path)
            if x == y:
                continue
            if x and y and x[0] == y[0] == "str":
                if allowed and pointer(path) not in allowed:
                    issues.append([path, "protected string changed"])
                compare(x[1], y[1], path, issues)
            else:
                issues.append([path, "JSON structure or non-string changed"])
    else:
        compare(a, b, "text", issues)
    for literal in args.keep:
        if not literal or literal not in a or a.count(literal) != b.count(literal):
            issues.append(["check required literal", literal])
    for label, count, limit in [("words", len(b.split()), args.max_words),
                                ("characters", len(b), args.max_chars)]:
        if limit is not None and count > limit:
            issues.append([label, count, "limit", limit])
    print(json.dumps({"words":len(b.split()), "characters":len(b),
                      "review":issues}, ensure_ascii=False, indent=2))
    return int(bool(issues))

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
