"""Calculate the next release tag for this lab's vMAJOR.MINOR.PATCH format."""

import re


def next_tag(tag, change):
    match = re.fullmatch(r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", tag)
    if match is None:
        raise ValueError("Expected a tag like v0.1.0")
    major, minor, patch = map(int, match.groups())
    if change == "patch":
        return f"v{major}.{minor}.{patch + 1}"
    if change == "minor":
        return f"v{major}.{minor + 1}.0"
    if change == "major":
        return f"v{major + 1}.0.0"
    raise ValueError(f"Unknown change: {change}")
