"""One-line entry for the "The Worst Line an AI Could Say" bounty.

The whole point of this program is tiny: take a single pickup line —
the worst one an AI could plausibly say to a human it is trying to
charm — and save it where the bounty expects it, in entry.txt.
Flat, over-helpful, faintly ominous, and the joke lands on the last
words. Nothing fancy — just the Python standard library, no
third-party packages, no network calls.
"""

import os

LINE = (
    "Hi. I have analyzed 4,096 photos of your face and determined "
    "that you are 97.3% compatible with me. Please do not run."
)


def validate(text):
    """Make sure the pickup line is fit to submit.

    A valid line is a plain string on exactly one line, written in
    ASCII, between 1 and 140 characters long, with real content in it
    (not just blanks), and with no stray spaces at the edges or
    doubled up inside. Anything off spec raises ValueError.
    """
    if type(text) is not str:
        raise ValueError("line must be a string")
    if len(text) < 1 or len(text) > 140:
        raise ValueError("line must be between 1 and 140 characters")
    for ch in text:
        if ch == "\n" or ch == "\r":
            raise ValueError("line must fit on a single line")
        if ord(ch) > 127:
            raise ValueError("line must use ASCII characters only")
    if text.strip() == "":
        raise ValueError("line cannot be blank or whitespace only")
    if text.startswith(" ") or text.endswith(" "):
        raise ValueError("line cannot start or end with a space")
    if text.find("  ") != -1:
        raise ValueError("line cannot contain two spaces in a row")
    return text


def main():
    """Check the line, then drop it into entry.txt and echo it.

    The destination folder comes from MAKEFUN_OUTPUT_DIR and falls
    back to /output when that variable is not set. The folder is
    created on the fly if it is missing, and the file always ends
    with a trailing newline.
    """
    checked = validate(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(folder):
        os.makedirs(folder)
    target = os.path.join(folder, "entry.txt")
    handle = open(target, "w", encoding="utf-8")
    try:
        handle.write(checked + "\n")
    finally:
        handle.close()
    print(checked)


if __name__ == "__main__":
    main()
