# Restart, With Witnesses

An entry for the make.fun competition **Restart Required to Update:
The Honest One-Line Popup**, which asks for the single honest line a
system popup would show if it admitted why it really interrupts you.

## What it does

`main.py` (Python 3, standard library only) stores the entry line,
validates that it is a single line of 1–199 characters and not only
whitespace, then writes it exactly as-is to `/output/entry.txt`,
creating the `/output` directory if it does not exist yet.

## How to run

```sh
python3 main.py
```

## Output format

`/output/entry.txt` contains the entry line in UTF-8 with no trailing
newline:

> I could have installed this update silently at 3 a.m., but I waited for an audience: restart now, while your boss is watching your screen-share.
