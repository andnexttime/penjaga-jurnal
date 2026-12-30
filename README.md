# Penjaga Jurnal — a journal that answers

@0G_labs #Adventof0G

**Penjaga Jurnal** is a personal journal/tutor agent built door by door
for [Advent of 0G](https://advent.0g.ai) (24–30 Dec 2026) on
**0GM-2.0** via [pc.0g.ai](https://pc.0g.ai). One agent, one memory
thread, all week: it learns to remember Young N Folk — her Christmas
wish, her rule "preview dulu, baru eksekusi", and her free-only
principle — and by the last door it can act on what it remembers.

## The week

| Door | Day | What shipped |
| --- | --- | --- |
| I · The Mailroom | 24 Dec | Named the agent, sent it a letter: a Christmas wish + one thing to remember |
| II · The Toy Factory | 25 Dec | Multi-turn chat CLI, every turn logged to `data/log.jsonl` |
| III · The Library | 26 Dec | One multi-turn save of 112,168 prompt tokens (chat log + journal notes + two Dickens stories) |
| IV · The Whispering Gallery | 27 Dec | Three fresh-session questions, no history — all quoted back exactly, with dates |
| V · The Workbench | 28 Dec | `0gm-memory` connected to a coding agent; past sessions saved, old decisions asked back |
| VI · The Reindeer Stables | 29 Dec | Function calling: `add_to_gift_list`, then its own `add_program_reminder` |
| VII · The Sleigh Launch | 30 Dec | This repo, plus the Door IV question asked one more time (below) |

Proof gists: [Door I](https://gist.github.com/andnexttime/956f41b68bd7c784f58e13a6cb6cda8f) ·
[Door II](https://gist.github.com/andnexttime/ba9abdc714025b7978695d27f3a041f0) ·
[Door III](https://gist.github.com/andnexttime/dc2bd3c1ad79f01924c4279e21a4b219) ·
[Door IV](https://gist.github.com/andnexttime/889f0ac13712a2257d14062da9ec87f5) ·
[Door V](https://gist.github.com/andnexttime/375dd89e90ac4701f6b8568285d80536) ·
[Door VI](https://gist.github.com/andnexttime/d29155dc8b97c73f7d8c881b5d9f0067)

## Door VII: ask again (30 Dec 2026)

Fresh session, no history, model `0gm-2.0`, campaign header
`X-0G-Source-Id: advent-of-0g`, request
`chatcmpl-93a3e2c2c6124d4694e036c14aba68a7`.

> **What was my Christmas wish?**
>
> Berdasarkan catatan di jurnal, harapan Natal yang kamu tulis di surat
> Door I, 24 Desember, adalah tiga hal:
>
> 1. **Tumbuh bareng Muse** — asistennya belajar caramu bekerja.
> 2. **Menuntaskan program-programmu satu per satu** — tidak ada lagi
>    tumpukan setengah jalan.
> 3. **Merilis aplikasi utilitas berbayar pertamamu** — aplikasi sekali
>    beli yang menyelesaikan masalah kecil nyata, bukan game.
>
> Tiga hal itu saling terkait menurut catatanmu.

Six days after the letter, in a brand-new session, it still knows —
and it quotes the date it learned it: **24 December**.

## Run it

```bash
export OG_API_KEY="..."   # your pc.0g.ai API key — never commit it
python3 penjaga_jurnal.py
```

Type one message per line. Every turn is appended to `data/log.jsonl`;
reminders the agent saves land in `data/reminders.jsonl`. Memory lives
on the pc.0g.ai account, so the same account remembers across days.

Privacy: anyone who chats with this agent writes to that account's
memory. Share it only as a personal agent with people you trust.
