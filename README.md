# Left on Read, One Sentence: Your Funniest Excuse

[![Make Fun bounty](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounties/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![Rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/wantorieta15/left-read-20261222-akun2/rank.svg)](https://make.fun/bounties/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![Reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/wantorieta15/left-read-20261222-akun2/reward.svg)](https://make.fun/bounties/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

Entry for the [Make Fun](https://make.fun) bounty
**"Left on Read, One Sentence: Your Funniest Excuse"**
(`u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa`):
one sentence, 1–240 characters, written to `entry.txt`.

## The entry

> I didn't reply because I read it in the shower, answered you out loud for a full minute, and my brain filed it under 'replied' until your '??' arrived six days later.

## Why it works

- **Almost-plausible excuse:** reading a message in the shower is a
  situation everyone recognizes, so the reader nods along immediately.
- **Dialogue inside one sentence:** the quoted `'replied'` and `'??'`
  give the sentence two small voices without needing a second sentence.
- **Escalation:** read it in the shower → answered out loud for a full
  minute → the brain filed it as done. Each clause raises the stakes.
- **Final punch:** the `'??'` arriving *six days* later wins head-to-head
  because it is the only beat told in the sender's voice, not the
  excuser's: two bare question marks prove the silence was noticed,
  measured, and finally called out, while "six days" turns a vague
  delay into a specific, shameful duration no stock excuse can match.
- **No stock excuses:** no falling asleep, no dead wifi, no dead phone.
  Just a specific, embarrassing, honest memory failure.
- **Clean flow:** zero em-dashes; commas and "and" keep it fast.

## Run

```bash
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)

MAKEFUN_OUTPUT_DIR=/tmp/left-read-a2-out python3 main.py
cat /tmp/left-read-a2-out/entry.txt
```

`main.py` uses only the Python standard library, asserts the entry is
1–240 characters, a single sentence and a single line, then writes it
directly to `entry.txt` with mode `0644`.

## License

MIT — see [LICENSE](LICENSE).
