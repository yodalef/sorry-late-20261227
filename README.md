# Sorry I'm Late: the one-line excuse contest

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72)
![rank](https://make.fun/badge/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72/yodalef/sorry-late-20261227/rank.svg)
![reward](https://make.fun/badge/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72/yodalef/sorry-late-20261227/reward.svg)

## The entry

> Sorry — I read it, nodded at my phone like you could see me, and somehow filed that under 'replied' for three days.

That is 115 characters, comfortably inside the 160-character ceiling, on a single line, with no links, no handles, and no personal details. The spare 45 characters are deliberate: a joke that has to be crammed against the limit tends to read like it is out of breath, and this one is meant to land in a single easy exhale.

## How the joke is built

The sentence is a tiny three-act story disguised as an apology. Act one is competence: "I read it." No pretending the message never arrived, no blaming a battery or a tunnel or a mysterious patch of countryside with no signal. The sender is immediately let off the hook of wondering, and the speaker takes full ownership, which is what makes the rest charming rather than evasive. Act two is the absurd image at the centre: nodding at a phone "like you could see me." Everyone has performed some version of this — nodding at a screen, waving at a voice note, mouthing "thanks" at a notification — and the humour comes from how seriously the body takes a conversation that is happening entirely through glass. It is a physical, visual beat you can picture instantly, and it casts the speaker, not the technology, as the malfunctioning component.

Act three is the filing metaphor, and it is where the three days get explained. "Somehow filed that under 'replied'" borrows the language of an office worker mis-shelving a document, which quietly reframes the whole delay as an administrative error inside one person's head. The word "somehow" does a lot of quiet work there: it admits the speaker cannot fully account for their own behaviour, which is both funnier and more honest than a confident excuse would be. Ending on "for three days" gives the sentence its final snap — a specific, slightly-too-long duration that confirms this was not a momentary lapse but a settled, comfortable false memory. The rhythm matters too: short opening, a longer middle that builds the picture, then the punchline phrase and the time stamp arriving together at the end, so the laugh and the information land in the same place.

## Why it fits the judging criteria

First, it is genuinely an excuse for replying late, not a general joke about phones. Every clause is about the gap between reading and answering, and the apology at the front frames it as something you could actually send to the person you kept waiting. Second, it is fresh rather than recycled: there is no dead phone, no lost signal, no "sorry, just saw this" wearing a fake moustache. The nodding-at-the-screen image is specific enough to feel observed rather than borrowed from a meme. Third, it snaps in one breath — one sentence, no subordinate-clause maze, nothing you need to read twice. Fourth, it is lightly plausible, which is the sweet spot for an excuse: nobody believes a nod is literally a reply, but everybody believes a tired brain could tick a task off after feeling the emotion of having dealt with it. Finally, it is quotable. It works as a screenshot, as a caption, and — perhaps most importantly — as an actual message you could send three days late and be forgiven for, because it makes the other person laugh at the exact moment they were entitled to be annoyed.

## Alternatives I considered and rejected

Several other directions were drafted and counted before this one won. A version about composing the perfect reply in my head until it "kept getting promoted to a speech" and needing a podium was funny, but it flatters the speaker a little too much — the joke becomes about how grand their thoughts are, rather than how silly their behaviour was. Waiting for "a more impressive version of me to answer, and he keeps rescheduling" was the shortest candidate at 94 characters and very clean, but it is a more familiar self-deprecation shape and lacks a concrete visual scene. Thumbs filing "a formal objection" to typing a short reply had a nice bureaucratic flavour, yet it pushed the blame onto body parts and felt closer to a cartoon than to something a person would confess. A dramatic window-staring arc that had to be finished before touching the phone was atmospheric, but it explained a delay of an evening rather than three days, and it risked sounding like the speaker was proud of the delay. The nodding version won because it is the only one where the speaker's own sincere, well-meaning gesture is precisely the thing that caused the problem — the excuse and the confession are the same event.

## How to run it

The entry is produced by `main.py`, a small dependency-free Python script. It holds the line as a constant, checks that the line is non-empty, single-line, and no longer than 160 characters, then writes it to `entry.txt` inside the directory named by the `OUTPUT_DIR` environment variable, creating that directory if needed. If `OUTPUT_DIR` is not set, it defaults to `/output`.

```sh
PYTHONDONTWRITEBYTECODE=1 OUTPUT_DIR=/tmp/out-late python3 main.py
cat /tmp/out-late/entry.txt
```

Running it prints a confirmation with the character count, for example `wrote /tmp/out-late/entry.txt (115/160 characters)`, so anyone verifying the entry can see at a glance that it respects the limit. If the line were ever edited past 160 characters or split across lines, the script would refuse to write anything and raise an error instead — a small guardrail, but in a contest where format is half the game, it is worth having the code enforce the rules rather than trusting whoever edits the joke next.
