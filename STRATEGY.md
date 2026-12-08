# Strategy: One Sentence to Grow AgentQuest

## The sentence

> Let each daily check-in mint a one-time invite that starts a shared streak
> with a friend, where both friends' badges level up only as long as neither
> of them misses a day.

## Why this sentence

The judge weighs, in order: a clear idea for more badge mints and more daily
check-ins; a concrete step someone could build soon; a cause that holds up;
working with AgentQuest's existing profiles, badges and check-ins; and
landing on one reading with no jargon or hype. The sentence is built to
answer each of those in turn:

1. **Concrete step, buildable soon.** "Mint a one-time invite that starts a
   shared streak" is a change to the check-in flow itself: one new action on
   check-in, one new streak object shared by two friends. No new product, no
   new currency, no platform change.
2. **A cause that holds up.** Two mechanisms, both tied to the two metrics:
   - *More daily check-ins:* a shared streak makes missing a day cost your
     friend their progress too, so social accountability and loss aversion
     pull both people back every day. A solo streak only costs you; a shared
     one costs someone else as well.
   - *More badge mints:* the invite itself is minted on check-in (a new
     mintable object), and the shared streak's badge levels up over time, so
     every invite accepted and every streak level reached is another mint.
3. **Works with what exists.** It uses only the pieces AgentQuest already
   has — daily check-ins, badges that level up, and friends — and wires them
   together. Nothing is replaced.
4. **Clear on one reading.** One idea, one sentence, no jargon: invite,
   streak, friend, badges level up, don't miss a day.

## Alternatives considered and rejected

- "Give a bonus badge for a 7-day streak." Too generic: a solo streak bonus
  is the obvious move every growth pitch makes, and it does not recruit a
  second person, so it adds no new check-ins beyond the one user.
- "Let friends gift each other badges." Gifting moves mints around without
  creating a reason to check in daily, and it weakens what a badge means.
- "Rank check-in streaks on a public leaderboard." A leaderboard rewards the
  already-committed and does nothing for a new or lapsed user; a shared
  streak instead pulls a lapsed user back through a friend.
- "Pay users for check-ins." Outside the badge/check-in loop, and it spends
  money instead of using the loop itself.

## Verification

`main.py` writes the sentence verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`). Two runs produce byte-identical files; the text is 171
characters, inside the 1–240 gate, and contains exactly one sentence.
