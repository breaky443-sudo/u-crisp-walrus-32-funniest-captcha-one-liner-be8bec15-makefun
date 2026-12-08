#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner (make.fun).

The judge compares one-liners pairwise, weighing in order: one line a
CAPTCHA says to a human proving they are not a robot; the joke lands
on the first read with a real twist or sting; the voice is the
machine's own -- polite, suspicious, faintly smug; tight within 200
characters; and a fresh angle, not a robot joke everyone has read.

Candidates scored against that brief:
1. "Please select all images with a traffic light. We already know you
   are human. We just enjoy watching you prove it." -- smug and
   polite, but two sentences soften the punch. (7.5)
2. "Click the bicycles. Slowly. The last robot did it in 0.4 seconds
   and we are still laughing about it." -- BEST. The 0.4-second
   measurement is pure machine: precise, suspicious, smug. 'Slowly'
   is the tell -- a human clicks slowly, a robot cannot help being
   fast, and the CAPTCHA knows it. (9)
3. "Prove you're not a robot by picking the crosswalks. No rush -- we
   have all day. You, apparently, do not." -- the power imbalance is
   funny, but 'we have all day' is a familiar smug line. (8.5)
4. "Select every image with a bus. Don't worry, the robots get this one
   wrong too. That's why they're not allowed in." -- muddled: the
   robots being wrong undercuts the premise. (6.5)
5. "Please confirm you are human by finding the fire hydrants. The
   robots already found them. They just can't admit it." -- a decent
   twist, but 'can't admit it' is vague. (7.5)
6. "Click all the traffic lights. If you miss one, we will assume you
   are a robot and, frankly, a bad one." -- sharp sting, but the
   threat is generic. (8)
7. "Select the images with stairs. Take your time -- we've already
   decided you're human, we just like the suspense." -- good smug
   power, but the suspense beat lands softer than the 0.4-second
   measurement. (8)

Why the winner works: the CAPTCHA's whole job is measuring how fast
you click, so the joke comes from its own instrument -- the timing.
'Slowly' is both the instruction and the trap, and 'we are still
laughing about it' is the faintly smug machine enjoying its small
power over the human. Fake politeness ('Please'), suspicion (the
timing), power (the judgement), all in one line.

Revision 2: 'we still laugh about it' is fine, but 'it' is vague --
it could mean the whole situation. 'That one' points at the specific
robot, the one that clicked in 0.4 seconds, and the CAPTCHA laughing
at a particular failed robot is smugger and more personal than laughing
at an abstraction. The line is done.
"""

LINE = (
    "Please click the bicycles slowly \u2014 the last robot did it in "
    "0.4 seconds, and we still laugh about that one."
)


def main():
    import os

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; set 0644 explicitly so it holds under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
