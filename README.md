# Snooze excuse — software-update angle

One-line entry for the make.fun bounty "Funniest one-line excuse for
hitting snooze" (slug `u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403`).

## Angle

Software-update / forced-restart mechanism: the brain is mid-install on
today's update, and restarting right now would corrupt the one file
that gets the sleeper up — motivation. The excuse treats waking up as
rebooting a machine during a system update, so five more minutes is
framed as protecting the install, not laziness.

## Output

Running the program prints exactly one English sentence of 147
characters (limit: 200), asking the alarm for five more minutes:

```
Alarm, give me five more minutes: my brain is installing today's update, and restarting now will corrupt the one file that gets me up — motivation.
```

## Run

```sh
python3 main.py
```

Python 3, standard library only (no imports at all). Deterministic:
every run prints the identical line.

## License

MIT — see `LICENSE`.
