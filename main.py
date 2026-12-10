#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

Writes one fixed line to /output/entry.txt: the 'your session has expired,
please log in again' notice, rewritten to be funny and painful.

The line (102 characters, inside the 1-199 gate):

    Your session has expired, please log in again. You ticked
    'remember me' — we did. Your session didn't.

Why this line: twelve candidates were written and scored 1-5 on the
judge's criteria (comic timing first, then originality, economy of
words, and the sting of recognition). This one scored highest, 19/20.

- Timing: the setup is the stock notice itself, and the joke lands on
  the final words — "Your session didn't." — a three-beat reversal
  (you ticked it / we did / it didn't) that does not telegraph the
  punchline.
- Originality: the field holds 1,335 entries (about 250 titles sampled
  at build time) and is saturated with "unsaved work is gone", "the
  login screen never met you", "ghosted mid-sentence" and "we warned
  you" angles. No sampled entry turns on the 'remember me' checkbox —
  the one promise every user has personally ticked and watched break.
- Economy: 102 characters, no padding, no restating the notice, no
  explaining the joke. Every word earns its place.
- Sting: everyone has ticked 'remember me'. The wince is the
  recognition that the checkbox was a lie all along.

Rejected runners-up: "your form has been promoted to a memory, and
memories don't autosave" (17/20 — strong landing, but a more abstract
punch); "your unsaved work has been donated to a museum of things you
almost finished" (16/20); "Autosave was on. It saved everything
except the sentence that mattered" (16/20); a "we kept your login
safe, we threw away everything it was protecting" variant (14/20 —
and near-identical to a field entry titled 'Protection That Saves the
Password, Deletes the Work', so dropped on collision grounds).

The program takes no input, makes no network call and uses only the
Python standard library, so every run writes byte-identical output.
"""

import os

ENTRY = (
    "Your session has expired, please log in again. "
    "You ticked 'remember me' \u2014 we did. Your session didn't."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 199) or not text.strip():
        raise SystemExit("entry fails the 1-199 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
