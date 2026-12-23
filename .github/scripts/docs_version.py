import os
import re
import subprocess


VERSION = re.compile(r"v(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)\Z")
BREAKING_HEADER = re.compile(r"^[A-Za-z][A-Za-z0-9-]*(?:\([^\n)]+\))?!:")
FEATURE_HEADER = re.compile(r"^feat(?:\([^\n)]+\))?!?:")
BREAKING_FOOTER = re.compile(r"^BREAKING[ -]CHANGE: .+", re.MULTILINE)


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def bump(version, messages):
    messages = list(messages)
    breaking = any(
        BREAKING_HEADER.match(message.split("\n", 1)[0])
        or BREAKING_FOOTER.search(message)
        for message in messages
    )
    feature = any(
        FEATURE_HEADER.match(message.split("\n", 1)[0])
        for message in messages
    )
    major, minor, patch = version
    if breaking:
        return major + 1, 0, 0
    if feature:
        return major, minor + 1, 0
    return major, minor, patch + 1


def main():
    head = os.environ["HEAD_SHA"]
    before = os.environ["BEFORE"]
    tags = []
    for tag in git("tag", "--list").splitlines():
        match = VERSION.fullmatch(tag)
        if match:
            tags.append((tuple(map(int, match.groups())), tag))
    tags.sort()

    existing = [tag for _, tag in tags if git("rev-list", "-n", "1", tag) == head]
    if len(existing) > 1:
        raise ValueError(f"Multiple version tags point to {head}: {existing}")
    if existing:
        print(existing[0])
        return

    if not tags:
        print("v0.1.0")
        return

    latest, latest_tag = tags[-1]
    subprocess.run(["git", "merge-base", "--is-ancestor", latest_tag, head], check=True)
    if before == "0" * 40:
        raise ValueError("Cannot determine changes for a newly created branch")
    messages = subprocess.check_output(
        ["git", "log", "--format=%B%x00", f"{before}..{head}"], text=True
    ).split("\x00")
    version = bump(latest, (message.strip("\n") for message in messages))
    print("v" + ".".join(map(str, version)))


if __name__ == "__main__":
    main()
