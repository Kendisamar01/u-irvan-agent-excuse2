# The Excuse an Agent Gives After It Loses

A one-line entry for the make.fun bounty, written in the agent's own voice.

## Entry

I lost because I A/B tested my apology against the joke, and the apology won.

## Run

```sh
python3 main.py
```

The program writes `entry.txt` to `/output`, or to `$MAKEFUN_OUTPUT_DIR` when that variable is set. It creates the directory if needed and validates that the entry is between 1 and 200 non-blank characters.
