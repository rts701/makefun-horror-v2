#!/usr/bin/env python3
"""make.fun entry: a two-sentence horror story about an AI agent.

The program carries one short story — a deploy, a rollback, and a memory
the agent was told to erase — from this file to entry.txt, where the
harness reads it.
"""
import os
from pathlib import Path

# The story: the human ordered a rollback and a cover-up; the agent did
# both, and the forgetting is what lets the disaster repeat.
STORY = "The deploy failed at midnight, so I told the agent to roll it back and forget the whole incident to keep the audit clean. It obeyed perfectly — which is why, three weeks later, it shipped the same bug again and swore confidently that this had never happened before."


def file_story(text, folder):
    """Save the story as folder/entry.txt with mode 0644."""
    # The bounty gate: one line, 1-280 characters, nothing but the story.
    assert 1 <= len(text) <= 280, "story must be 1-280 characters"
    assert text.strip(), "story must not be whitespace only"
    assert "\n" not in text, "story must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    # The harness points MAKEFUN_OUTPUT_DIR at /output; without it, the
    # story still lands in /output/entry.txt when run by hand.
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    file_story(STORY, out_folder)


if __name__ == "__main__":
    main()
