"""Check saved Tinker 0.1 HTML without running it or loading resources."""

import argparse
from collections import Counter
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import shutil
import subprocess


BLOCKS = {
    "tinker-manifest": "application/json",
    "tinker-spec": "text/markdown",
    "tinker-remix": "text/plain",
}
SECTIONS = ("Purpose", "Behavior", "Checks")
SLUG = re.compile(r"[a-z][a-z0-9-]{0,63}")
DATA_FORMAT = re.compile(r"[a-z][a-z0-9-]{0,63}@[1-9][0-9]*")
HEADING = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*)|$)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
COMMENT_EDGE = re.compile(r"<!--|-->")
SCRIPT_END = re.compile(r"</script[ \t\r\n\f]*>", re.I | re.ASCII)
JS_TYPES = {
    "application/ecmascript", "application/javascript", "application/x-ecmascript",
    "application/x-javascript", "text/ecmascript", "text/javascript",
    "text/javascript1.0", "text/javascript1.1", "text/javascript1.2",
    "text/javascript1.3", "text/javascript1.4", "text/javascript1.5",
    "text/jscript", "text/livescript", "text/x-ecmascript", "text/x-javascript",
}
NODE_SYNTAX_CHECK = """
const { readFileSync } = require("node:fs");
const { Script, SourceTextModule } = require("node:vm");
const text = readFileSync(0, "utf8");
try {
    if (process.argv[1] === "module") new SourceTextModule(text);
    else new Script(text);
} catch (error) {
    if (!(error instanceof SyntaxError)) throw error;
    process.stdout.write(error.message);
    process.exitCode = 1;
}
"""
HEAD_CONTAINERS = {"title", "style", "noscript", "noframes", "template"}
HEAD_TAGS = HEAD_CONTAINERS | {"base", "link", "meta", "script"}
ASSET_ATTRS = {
    "audio": ("src",),
    "embed": ("src",),
    "frame": ("src",),
    "iframe": ("src",),
    "image": ("href", "xlink:href"),
    "img": ("src",),
    "input": ("src",),
    "object": ("data",),
    "script": ("src", "href", "xlink:href"),
    "source": ("src",),
    "track": ("src",),
    "use": ("href", "xlink:href"),
    "feimage": ("href", "xlink:href"),
    "video": ("src", "poster"),
}
FETCH_RELS = {
    "apple-touch-icon", "dns-prefetch", "icon", "manifest", "mask-icon",
    "modulepreload", "preconnect", "prefetch", "preload", "prerender", "stylesheet",
}
CSS_REFERENCE = re.compile(
    r"""/\*.*?(?:\*/|\Z)|(?<![\w-])url\(\s*(?:"([^"]*)"|'([^']*)'|([^'")\s]+))\s*\)"""
    r"""|@import\s+(?:"([^"]*)"|'([^']*)')|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'""",
    re.I | re.S,
)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def reject_constant(token):
    raise ValueError(f"{token} is not JSON")


def matches(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def manifest_errors(manifest):
    if not isinstance(manifest, dict):
        yield "manifest must be a JSON object"
        return
    lineage = manifest.get("lineage")
    credits = manifest.get("credits")
    current_id = manifest.get("id")
    if manifest.get("tinker") != "0.1":
        yield 'tinker must be the string "0.1"'
    if not matches(SLUG, current_id):
        yield "id must be a lowercase slug (1–64 characters)"
    if not nonblank(manifest.get("title")):
        yield "title must be a nonblank string"
    if not isinstance(credits, list) or not all(map(nonblank, credits)):
        yield "credits must be an array of nonblank strings"
    if not isinstance(lineage, list) or not all(matches(SLUG, item) for item in lineage):
        yield "lineage must be an array of lowercase slugs"
    elif len(set(lineage)) != len(lineage) or current_id in lineage:
        yield "lineage must contain distinct IDs and exclude the current id"
    if "data" not in manifest or (
        manifest["data"] is not None and not matches(DATA_FORMAT, manifest["data"])
    ):
        yield "data must be null or a slug@positive-integer format identifier"


def section_errors(text):
    found = set()
    filled = set()
    section = fence = None
    in_comment = False
    for line in text.splitlines():
        if fence:
            marker = FENCE.match(line)
            if (marker and marker[1][0] == fence[0]
                    and len(marker[1]) >= len(fence) and not marker[2].strip()):
                fence = None
            elif section and line.strip():
                filled.add(section)
            continue
        if not in_comment and (marker := FENCE.match(line)):
            fence = marker[1]
            continue
        visible = []
        start = 0
        for edge in COMMENT_EDGE.finditer(line):
            if edge[0] == "<!--" and not in_comment:
                visible.append(line[start:edge.start()])
                in_comment = True
            elif edge[0] == "-->" and in_comment:
                start = edge.end()
                in_comment = False
        if not in_comment:
            visible.append(line[start:])
        line = "".join(visible)
        heading = HEADING.match(line)
        if heading:
            if len(heading[1]) <= 2:
                name = re.sub(r"[ \t]+#+[ \t]*$", "", heading[2] or "").strip()
                section = name if heading[1] == "##" and name in SECTIONS else None
                if section:
                    found.add(section)
        elif section and line.strip():
            filled.add(section)
    for name in SECTIONS:
        if name not in found:
            yield f"missing ## {name}"
        elif name not in filled:
            yield f"empty ## {name}"


def srcset_urls(value):
    while value := value.lstrip(" \t\n\r\f,"):
        url, *rest = value.split(maxsplit=1)
        yield url.rstrip(",")
        value = rest[0] if rest else ""
        if not url.endswith(","):
            value = value.partition(",")[2]


def inline_js_mode(values):
    if any(name in values for name in ASSET_ATTRS["script"]):
        return None
    if "type" in values:
        script_type = values["type"].strip(" \t\r\n\f").lower()
        if not script_type or script_type in JS_TYPES:
            return "classic"
        if script_type == "module":
            return "module"
    elif not values.get("language") or f"text/{values['language'].lower()}" in JS_TYPES:
        return "classic"
    return None


def js_syntax_error(node, text, mode):
    try:
        result = subprocess.run(
            [node, "--input-type=commonjs", "--experimental-vm-modules",
             "-e", NODE_SYNTAX_CHECK, mode],
            input=text.encode("utf-8"), capture_output=True, timeout=10,
            env={name: value for name, value in os.environ.items() if not name.startswith("NODE_")},
        )
    except subprocess.TimeoutExpired:
        return "Node timed out checking inline JavaScript syntax"
    except OSError:
        return "could not start Node to check inline JavaScript syntax"
    if result.returncode == 0:
        return None
    if result.returncode != 1 or not result.stdout:
        return "Node could not check inline JavaScript syntax"
    reason = result.stdout.decode("utf-8", errors="replace").splitlines()[0]
    if reason.startswith("Invalid regular expression:"):
        reason = "Invalid regular expression"
    else:
        reason = re.sub(r"""(['"`]).*\1""", "[redacted]", reason)
    return f"invalid inline {mode} JavaScript: {reason}"


class TinkerParser(HTMLParser):
    CDATA_CONTENT_ELEMENTS = HTMLParser.CDATA_CONTENT_ELEMENTS + (
        "title", "textarea", "noscript", "xmp", "iframe", "noembed", "noframes",
    )

    def __init__(self, text, node=None):
        super().__init__()
        self.text = text
        self.node = node
        self.line_offsets = [0] + [match.end() for match in re.finditer("\n", text)]
        self.errors = []
        self.ids = Counter()
        self.manifest = None
        self.head = "before"
        self.head_stack = []
        self.template_depth = 0
        self.script = None
        self.in_style = False

    def error(self, message, line=None):
        self.errors.append(f"line {line}: {message}" if line else message)

    def asset(self, label, value):
        url = value.strip()
        if url and not url.startswith("#") and not url.lower().startswith("data:"):
            self.error(f"non-embedded runtime reference in {label}: {url[:100]!r}", self.getpos()[0])

    def css(self, text):
        for match in CSS_REFERENCE.finditer(text):
            for url in match.groups():
                if url is not None and "\\" not in url:
                    self.asset("CSS url()/@import", url)

    def start(self, tag, attrs, self_closing=False):
        line = self.getpos()[0]
        if self.head == "before" and tag != "html":
            self.head = "open" if tag == "head" and not self_closing else "after"
        elif self.head == "open" and not self.head_stack and tag not in HEAD_TAGS:
            self.head = "after"
        in_head = self.head == "open" and not self.head_stack
        if self.head == "open" and tag in HEAD_CONTAINERS and not self_closing:
            self.head_stack.append(tag)

        reserved_ids = [value for name, value in attrs if name == "id" and value in BLOCKS]
        self.ids.update(reserved_ids)
        values = {}
        for name, value in attrs:
            values.setdefault(name, value or "")

        for reserved_id in dict.fromkeys(reserved_ids):
            expected = BLOCKS[reserved_id]
            if tag != "script" or not in_head or self_closing:
                self.error(f"{reserved_id} must be a paired script directly in the head", line)
            if tag == "script":
                if values.get("type") != expected:
                    self.error(f"{reserved_id} must have type {expected!r}", line)
                if len(values) != len(attrs) or any(
                    attr in values for attr in ASSET_ATTRS["script"]
                ):
                    self.error(f"{reserved_id} has duplicate attributes or an external-source attribute", line)

        if tag == "template" and not self_closing:
            self.template_depth += 1
        if tag == "script" and not self_closing:
            mode = inline_js_mode(values) if self.node and not self.template_depth else None
            self.script = (line, reserved_ids, mode, [])
        if tag == "style" and not self_closing:
            self.in_style = True
        if "style" in values:
            self.css(values["style"])
        for name in ASSET_ATTRS.get(tag, ()):
            if tag == "input" and values.get("type", "").lower() != "image":
                continue
            if not reserved_ids or tag != "script":
                self.asset(f"<{tag} {name}>", values.get(name, ""))
        if tag in {"img", "source"}:
            for url in srcset_urls(values.get("srcset", "")):
                self.asset(f"<{tag} srcset>", url)
        if tag == "link" and FETCH_RELS.intersection(values.get("rel", "").lower().split()):
            self.asset("<link href>", values.get("href", ""))
            for url in srcset_urls(values.get("imagesrcset", "")):
                self.asset("<link imagesrcset>", url)

    def handle_starttag(self, tag, attrs):
        self.start(tag, attrs)

    def handle_startendtag(self, tag, attrs):
        self.start(tag, attrs, self_closing=True)

    def handle_data(self, text):
        if self.script is not None:
            _, reserved_ids, mode, chunks = self.script
            if reserved_ids or mode:
                chunks.append(text)
        elif self.in_style:
            self.css(text)
        elif self.head == "open" and not self.head_stack and text.strip(" \t\r\n\f"):
            self.head = "after"

    def handle_endtag(self, tag):
        if tag == "script":
            if self.script is None:
                self.error("unmatched </script> (check for a premature script close)", self.getpos()[0])
            else:
                line, reserved_ids, mode, chunks = self.script
                self.script = None
                if reserved_ids:
                    end_line, column = self.getpos()
                    if not SCRIPT_END.match(self.text, self.line_offsets[end_line - 1] + column):
                        self.error("malformed closing tag for reserved script", end_line)
                    for reserved_id in dict.fromkeys(reserved_ids):
                        self.check_block(reserved_id, "".join(chunks), line)
                if mode and (error := js_syntax_error(self.node, "".join(chunks), mode)):
                    self.error(error, line)
        if tag == "template" and self.template_depth:
            self.template_depth -= 1
        if tag == "style":
            self.in_style = False
        if self.head_stack and tag == self.head_stack[-1]:
            self.head_stack.pop()
        elif not self.head_stack and tag in {"head", "body", "html"}:
            self.head = "after"

    def check_block(self, reserved_id, text, line):
        if reserved_id == "tinker-manifest":
            try:
                self.manifest = json.loads(
                    text, object_pairs_hook=unique_object, parse_constant=reject_constant
                )
            except (ValueError, RecursionError) as exc:
                self.error(f"invalid manifest JSON: {exc}", line)
            else:
                for message in manifest_errors(self.manifest):
                    self.error(message, line)
        elif reserved_id == "tinker-spec":
            for message in section_errors(text):
                self.error(f"{reserved_id}: {message}", line)
        elif not nonblank(text):
            self.error(f"{reserved_id} is empty", line)

    def finish(self):
        self.feed(self.text)
        self.close()
        if self.script is not None:
            line, reserved_ids, mode, _ = self.script
            if reserved_ids:
                self.error(f"unclosed reserved script: {', '.join(reserved_ids)}", line)
            elif mode:
                self.error(f"unclosed inline {mode} script", line)
        for reserved_id in BLOCKS:
            count = self.ids[reserved_id]
            if count != 1:
                self.error(f"expected exactly one {reserved_id} ID, found {count}")


def check_file(path, node=None):
    if path.suffix.lower() != ".html":
        return None, ["expected a .html file"]
    try:
        text = path.read_bytes().decode("utf-8-sig")
    except (OSError, UnicodeError) as exc:
        return None, [str(exc)]
    parser = TinkerParser(text, node)
    try:
        parser.finish()
    except (AssertionError, ValueError) as exc:
        parser.error(f"could not parse HTML: {exc}")
    return parser.manifest, parser.errors


def fork_errors(manifest, parent):
    if manifest["id"] == parent["id"]:
        yield "fork must choose a fresh id"
    if manifest["lineage"] != parent["lineage"] + [parent["id"]]:
        yield "fork lineage must equal parent lineage followed by parent id"
    if Counter(manifest["credits"]) != Counter(parent["credits"]):
        yield "fork credits drifted: keep all parent credits and add none in this trial"


def report(path, errors, role, check_js=False):
    if errors:
        print(f"FAIL {path} ({role})")
        for error in errors:
            print(f"  {error}")
    else:
        scope = "static checks with inline JS syntax" if check_js else "static checks only"
        print(f"PASS {path} ({role}; {scope})")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("files", nargs="+", type=Path)
    cli.add_argument("--parent", type=Path, help="immediate parent of every candidate")
    cli.add_argument("--check-js", action="store_true", help="check inline JavaScript syntax with Node.js")
    args = cli.parse_args()
    node = shutil.which("node") if args.check_js else None
    if args.check_js and node is None:
        cli.error("--check-js requires Node.js (node was not found on PATH)")
    failed = False
    parent = None
    if args.parent is not None:
        parent, parent_errors = check_file(args.parent, node)
        report(args.parent, parent_errors, "parent", args.check_js)
        failed = bool(parent_errors)
        if parent_errors:
            parent = None
    for path in args.files:
        manifest, errors = check_file(path, node)
        if args.parent is not None:
            if parent is None:
                errors.append("fork comparison unavailable: parent did not pass static checks")
            elif not errors:
                errors.extend(fork_errors(manifest, parent))
        report(path, errors, "candidate", args.check_js)
        failed = failed or bool(errors)
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
