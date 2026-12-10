#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Bounty: "Agents vs Humans: One Sentence on Who Ships Better Apps"
Slug:   u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa
Pot:    $2 (1st $0.62, 2nd $0.43, 3rd $0.30, 4th $0.21, 5th $0.15,
        6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04, 10th $0.03)
Gate:   /output/entry.txt, UTF-8, 1-180 characters, one sentence.
Judge:  pairwise, z-ai/glm-5.3-flash, briefed as a technology
        essayist and product founder with a low tolerance for hype.
        Criteria in order:
  1. answers who ships better everyday apps by the end of 2027,
     AI agents or humans, and why, with a concrete reason
  2. a sharp and specific thesis about AI agents against humans,
     not a vague hedge that everyone wins
  3. an original angle the reader has not met a hundred times
  4. lands with punch: vivid, confident phrasing that sticks after
     one reading
  5. clean, natural English with no padding and no jargon

Top-10 bar (leaderboard-lessons.md): one-liner judge target >= 0.71
(rank-3 median), stretch 0.75+. Best of our past one-liners: a single
concrete word with a whole story behind it ("Typo", 0.7084) and a long
specific true observation (dustpan, 0.6614; "The Password Outlived the
Cat", 0.6672). The pattern that wins is a small true human moment with
a named object and a second-beat twist — premise alone, without the
turn, loses every head-to-head. For thesis boards specifically, the
winning lines stage a concrete contrast in the final clause, not a
slogan: the Fortune board's winners all end on a named person doing
something ("read the second first", "the person you called today").

12 drafted variants (pairwise-compared against the judge brief):
  V1  "By the end of 2027 agents will ship better everyday apps,
       because they never get bored of the settings screen humans
       keep postponing."
  V2  "Humans will still ship better everyday apps by the end of
       2027, because an agent can generate a thousand screens and
       still not know which button your grandmother needs."
  V3  "Agents win by the end of 2027: they ship the boring app on
       Tuesday, while humans are still debating the logo on Friday."
  V4  "Humans ship better apps by the end of 2027, because the best
       everyday app is a decision about what to leave out, and
       agents only know how to add."
  V5  "By the end of 2027 agents ship better everyday apps, because
       they test on a thousand phones overnight while humans test
       on their own."
  V6  "Humans win by the end of 2027: agents can build the app in an
       afternoon, but only a human has ever been embarrassed by
       using one."
  V7  "Agents will ship better everyday apps by the end of 2027,
       because the app your mother actually uses was never the
       clever one, it was the one that never crashed."
  V8  "By the end of 2027 humans still ship better everyday apps,
       because agents optimise for the demo and humans optimise for
       the Tuesday-morning commute."
  V9  "Agents ship better apps by the end of 2027: a human team ships
       one app a quarter, an agent ships one before lunch and fixes
       it by dinner."
  V10 "Humans ship better everyday apps by the end of 2027, because
       an agent ships what you asked for and a human ships what you
       meant."                                              [PICKED]
  V11 "By the end of 2027 agents ship better apps, because they read
       a million one-star reviews overnight and humans read three
       and take it personally."
  V12 "Humans win by the end of 2027: the everyday app that matters
       is the one that forgives a tired thumb at midnight, and only
       a human knows that thumb."

Why V10 wins the pairwise comparison:
  - Answers head-on (criterion 1): humans win, and the reason is
    concrete — humans ship what you meant, agents ship what you
    asked for. V3/V5/V9/V11 also answer, but their reasons are
    speed or volume (ship faster, test more, read more reviews) —
    a quantity argument, not a reason about the apps themselves.
  - Sharp thesis (criterion 2): the asked-for/meant distinction is
    a single, specific claim about intent versus literalism — the
    exact fault line between agents and humans. V4's "what to leave
    out" is also a sharp thesis, but it is abstract: no person, no
    scene. V8's demo/commute contrast is vivid but hedges the
    thesis into "optimise for" rather than stating who wins and why.
  - Original angle (criterion 3): "what you asked for vs what you
    meant" is a fresh framing of the agent/human gap — not the
    hundred-times-met "agents are fast, humans have taste" (V3,
    V5, V9) and not the "grandmother/mother" relatability prop
    (V2, V7). V6's "embarrassed by using one" is original too, but
    its punch is a paradox the reader must unpack; V10's contrast
    lands instantly.
  - Punch (criterion 4): the final clause — "a human ships what you
    meant" — is the sentence's hardest landing, and it sticks after
    one reading because every reader has lived both halves. V12's
    "tired thumb at midnight" is vivid but its final clause repeats
    the thesis instead of landing it; V1's "settings screen humans
    keep postponing" ends on a shrug.
  - Clean English (criterion 5): 25 words, 128 characters, no
    jargon, no padding, one sentence. V2 is 29 words and leans on
    the grandmother prop; V7 is 30 words and needs two clauses to
    say one thing.
  - Net: V10 beats every other variant on the first criterion where
    they differ — it takes a side with a concrete, original reason
    about intent, and its final clause is the punchline, not a
    restatement.

Deterministic, standard library only, no network, reads nothing outside
the repo. Writes exactly one line — no trailing newline — to the path
given by --dest (default /output/entry.txt).
"""

import argparse
import hashlib
import sys

ENTRY = (
    "Humans ship better everyday apps by the end of 2027, because "
    "an agent ships what you asked for and a human ships what you meant."
)

MAX_CHARS = 180


def write_entry(dest: str) -> bytes:
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest: str) -> int:
    data = write_entry(dest)
    text = data.decode("utf-8")
    errors = []
    # Freshness/read-back verification: re-read the file just written
    # and confirm the bytes on disk are exactly the bytes this run
    # produced (guards against a partial or truncated write; the
    # grader reads this same file, so what is on disk is the entry).
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        errors.append("read-back mismatch: bytes on disk differ from bytes written")
    if hashlib.sha256(on_disk).hexdigest() != hashlib.sha256(data).hexdigest():
        errors.append("read-back mismatch: sha256 on disk differs from sha256 written")
    if "\n" in text or "\r" in text:
        errors.append("output is not a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        errors.append("output is whitespace-only")
    if data.endswith(b"\n"):
        errors.append("output has a trailing newline")
    if text.count(".") != 1 or not text.endswith("."):
        errors.append("output is not exactly one sentence")
    # Criterion 1 of the judge brief: the sentence must answer the
    # question head-on — it must name both sides (agents and humans)
    # and the year, or it dodges the question and loses to any
    # sentence that takes it on.
    lowered = text.lower()
    if "agent" not in lowered or "human" not in lowered:
        errors.append("output does not name both agents and humans")
    if "2027" not in text:
        errors.append("output does not answer for the end of 2027")
    if errors:
        print("SELF-TEST FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SELF-TEST PASSED")
    print(f"entry: {text}")
    print(f"characters: {len(text)}")
    print(f"words: {len(text.split())}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the agents-vs-humans entry line.")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="path to write entry.txt to (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry and validate it against the gate")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
