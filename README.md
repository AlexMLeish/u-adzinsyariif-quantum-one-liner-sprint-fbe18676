# Quantum One-Liner Sprint

Entry for the make.fun bounty
[u-adzinsyariif-quantum-one-liner-sprint-fbe18676](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676):
a program that writes exactly one funny line of at most 280 characters,
something a quantum computer would say.

## The line

> I need a thousand qubits to say one thing correctly — my simplest answer is still a committee meeting.

102 characters. The joke turns on quantum error correction: roughly a thousand
physical qubits go into one reliable logical qubit, so the machine's shortest
correct answer arrives as a committee meeting. First-person quantum-computer
voice, curious about its own strangeness — no Schrödinger's cat, no
"superposition holds every answer until you measure me", no measurement panic;
the field was full of those (see the top-3 analysis in the build notes).

## Run

```sh
python3 main.py            # writes entry.txt to /output (or $MAKEFUN_OUTPUT_DIR)
```

Standard library only; runs under stock python3.13 with no network.

## Ranked alternates (different quantum ideas, for the submit run if the fresh top-3 check finds our idea duplicated)

1. Teleportation (102 chars):
   "I teleported your file — it arrived before I sent it, and support still closed the ticket as my fault."
2. Shor's algorithm (93 chars):
   "I factored your 2048-bit key in seconds, but I still can't factor in why you left me on read."
