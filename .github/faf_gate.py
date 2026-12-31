"""Validate the public PR attestation. Keep full review logs off GitHub."""
import json
import os
from pathlib import Path
import re


def validate(body, sha):
    values = {}
    for line in (body or "").splitlines():
        if line.startswith("FAF-"):
            key, sep, value = line.partition(":")
            if not sep or key in values:
                raise ValueError("Malformed or duplicate FAF field")
            values[key] = value.strip()
    if not re.fullmatch("[0-9a-f]{40}", sha) or values.get("FAF-Head") != sha:
        raise ValueError("Supply the current full PR head SHA in FAF-Head")
    if {values.get("FAF-Author"), values.get("FAF-Reviewer")} != {"Claude Code", "Codex"}:
        raise ValueError("Two distinct tools required")
    if values.get("FAF-Review") != "PASS" or values.get("FAF-Tests") != "PASS":
        raise ValueError("Review or tests pending")


def main():
    for path in ["AGENTS.md", "CLAUDE.md"]:
        if "FAF-REVIEW.md" not in Path(path).read_text(encoding="utf8"):
            raise ValueError("Missing FAF reference in " + path)
    guide = Path("FAF-REVIEW.md").read_text(encoding="utf8")
    sha = "a" * 40
    sample = ("FAF-Head: " + sha + "\nFAF-Author: Codex\nFAF-Reviewer: Claude Code"
              "\nFAF-Review: PASS\nFAF-Tests: PASS")
    if any(line.partition(":")[0] not in guide for line in sample.splitlines()):
        raise ValueError("Update FAF-REVIEW.md")
    validate(sample, sha)
    for invalid in ("", sample.replace(sha, "b" * 40), sample.replace("Claude Code", "Codex"),
                    sample.replace("PASS", "BLOCKED", 1), sample[:-4], sample + "\nFAF-Tests: PASS"):
        try:
            validate(invalid, sha)
        except ValueError:
            continue
        raise RuntimeError("Invalid attestation accepted")
    if os.environ.get("GITHUB_EVENT_NAME") == "pull_request":
        pr = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf8"))["pull_request"]
        validate(pr["body"], pr["head"]["sha"])
    print("FAF checks passed")


if __name__ == "__main__":
    main()
