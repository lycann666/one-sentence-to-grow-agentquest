#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Entry for the make.fun bounty "One Sentence to Grow AgentQuest"
(u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

The program writes one sentence — the best idea for growing AgentQuest
toward more badge mints and more daily check-ins — to /output/entry.txt.

The idea: every daily check-in mints a small dated badge that stacks into
a visible collection on the member's profile, so finishing the collection
becomes the reason to come back tomorrow. One mint per check-in means the
check-in loop itself produces the badge volume, and the visible collection
gives members a daily reason to return.
"""

import argparse
import os
import sys

ENTRY = (
    "Let every daily check-in mint a small dated badge that stacks into a "
    "visible collection on the member's profile, so finishing the collection "
    "becomes the reason to come back tomorrow."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"

# Gate from the competition rules: /output/entry.txt must be UTF-8 text
# of 1 to 240 characters, not only white space.
MIN_LENGTH = 1
MAX_LENGTH = 240


def resolve_output_path(cli_path):
    """Pick the output path: CLI flag wins, then ENTRY_OUTPUT, then default."""
    if cli_path:
        return cli_path
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    return DEFAULT_OUTPUT_PATH


def parse_args(argv):
    """Parse the optional --output flag for local runs and tests."""
    parser = argparse.ArgumentParser(
        description="Write the AgentQuest growth sentence to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="where to write the sentence (default: %(default)s)",
    )
    return parser.parse_args(argv)


def validate(text):
    """Check the entry against the competition gate before writing."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            "entry is %d characters, gate requires %d-%d"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return True


def main(argv=None):
    """Write the entry sentence to entry.txt and verify it."""
    args = parse_args(argv)
    output_path = resolve_output_path(args.output)
    validate(ENTRY)

    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    if written != ENTRY:
        print("ERROR: written text does not match the entry", file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(written), output_path))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
