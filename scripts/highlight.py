"""Escape and color generated KQL, Sigma YAML, and LogScale CQL without client-side code."""

from __future__ import annotations

import html
import re

KQL_TOKEN = re.compile(
    r'(?P<comment>//[^\n]*)'
    r'|(?P<string>"(?:\\.|[^"\\])*"|\'(?:\'\'|\\.|[^\'])*\')'
    r'|(?P<number>\b\d+(?:\.\d+)?(?:ms|s|m|h|d|w)?\b)'
    r'|(?P<name>[A-Za-z_][A-Za-z0-9_]*)'
    r'|(?P<other>.)',
    re.DOTALL,
)
KQL_KEYWORDS = {
    "and", "as", "by", "contains", "endswith", "extend", "false", "in",
    "join", "kind", "let", "not", "on", "or", "project", "startswith",
    "summarize", "true", "where",
}
KQL_TABLES = {"DeviceProcessEvents", "DeviceNetworkEvents", "DeviceFileCertificateInfo"}
KQL_OPERATORS = set("|=~<>!(),.+-")

YAML_KEY = re.compile(r"(?P<prefix>^[ \t]*(?:-[ \t]+)?)(?P<key>[A-Za-z_][A-Za-z0-9_|~-]*)(?P<colon>:(?:[ \t]+|$))(?P<tail>.*)$")
YAML_TOKEN = re.compile(
    r'(?P<string>"(?:\\.|[^"\\])*"|\'(?:\'\'|[^\'])*\')'
    r'|(?P<url>https://[^\s]+)'
    r'|(?P<comment>#[^\n]*)'
    r'|(?P<boolean>\b(?:true|false|null)\b)'
    r'|(?P<number>\b\d+(?:\.\d+)?\b)'
    r'|(?P<value>[A-Za-z_][^\s#:\'\"]*)'
    r'|(?P<other>.)',
    re.DOTALL | re.IGNORECASE,
)
LOGSCALE_TOKEN = re.compile(
    r'(?P<comment>//[^\n]*)'
    r'|(?P<regex>/(?:\\.|[^/\\\n])+/[a-z]*)'
    r'|(?P<number>\b\d+\b)'
    r'|(?P<name>[#@]?[A-Za-z_][A-Za-z0-9_]*)'
    r'|(?P<other>.)', re.DOTALL,
)


def span(kind: str, value: str) -> str:
    return f'<span class="tok-{kind}">{html.escape(value)}</span>'


def highlight_kql(source: str) -> str:
    result: list[str] = []
    for match in KQL_TOKEN.finditer(source):
        value = match.group()
        kind = match.lastgroup
        if kind == "name":
            if value.lower() in KQL_KEYWORDS:
                kind = "keyword"
            elif value in KQL_TABLES:
                kind = "table"
            elif source[match.end():].lstrip().startswith("("):
                kind = "function"
            else:
                kind = None
        elif kind == "other":
            kind = "operator" if value in KQL_OPERATORS else None
        result.append(span(kind, value) if kind else html.escape(value))
    return "".join(result)


def highlight_yaml(source: str) -> str:
    result: list[str] = []
    for line in source.splitlines(keepends=True):
        newline = "\n" if line.endswith("\n") else ""
        content = line[:-1] if newline else line
        key = YAML_KEY.match(content)
        if key:
            result.extend((html.escape(key["prefix"]), span("key", key["key"]),
                           html.escape(key["colon"])))
            content = key["tail"]
        for match in YAML_TOKEN.finditer(content):
            kind = match.lastgroup
            value = match.group()
            if kind == "other":
                kind = "operator" if value in "-:|" else None
            result.append(span(kind, value) if kind else html.escape(value))
        result.append(newline)
    return "".join(result)


def highlight_logscale(source: str) -> str:
    result: list[str] = []
    for match in LOGSCALE_TOKEN.finditer(source):
        value = match.group()
        kind = match.lastgroup
        if kind == "name":
            if value in ("#event_simpleName", "event_platform", "ImageFileName", "DomainName"):
                kind = "key"
            elif value == "table":
                kind = "function"
            else:
                kind = None
        elif kind == "regex":
            kind = "string"
        elif kind == "other":
            kind = "operator" if value in "|=(),[]" else None
        result.append(span(kind, value) if kind else html.escape(value))
    return "".join(result)


def highlight_code(source: str, language: str) -> str:
    if language == "kql":
        return highlight_kql(source)
    if language == "yaml":
        return highlight_yaml(source)
    if language == "logscale":
        return highlight_logscale(source)
    raise ValueError(f"unsupported highlighting language: {language}")
