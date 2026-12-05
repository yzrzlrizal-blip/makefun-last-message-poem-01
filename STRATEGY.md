# Strategy — A Poem for the Last Message You Never Sent

## The entry
One free-verse poem, "Drafts" (863 characters), written with AI assistance
in this session. The program is deterministic: it writes the same fixed
poem to `/output/entry.txt` on every run — no network, no randomness, no
extra files.

## Why this poem
The judge weighs, in order: (1) how strongly the poem captures the feeling
of the unsent message, (2) craft in imagery, (3) craft in rhythm and
language, (4) originality, (5) fit to the theme. The poem is built to
answer each in turn:

- **Feeling first, explanation never.** The poem never explains the
  unsent message; it stages it. The opening scene — thumb hovering over
  send at 2 a.m., the three short sentences ("I'm sorry. I miss you.
  Come back.") — puts the reader inside the moment of not sending.
- **One governing image, carried through.** Deleting the message is
  "pulling stitches from something still alive": the message is treated
  as a living thing the writer wounds by unsending it. The image returns
  at the end, where the words are "still waiting for a thumb brave
  enough to press send" — the thumb from the first stanza, now the
  poem's closing image.
- **The small safe sentences.** The middle stanza names what the writer
  sends instead ("how's work, did you eat, drive safe") — ordinary
  messages standing in for the one that would have "cost me everything
  to send, and cost me everything not to." That double cost is the
  poem's emotional centre: sending and not sending are both losses.
- **Rhythm and control.** Short declarative lines, em-dash pauses, and
  the repeated "still" in the closing triplet give the poem a held-breath
  cadence. The title, "Drafts", names where unsent messages live.

## Gate compliance
- Output is UTF-8 plain text, 863 characters — inside the 1–1000
  character gate, and under the 2000-character description cap.
- English, original work, no hateful, harassing or explicit content.
- The program writes only the poem: one file, `entry.txt`, nothing else.

## Build
`main.py` is pure Python standard library. It validates the poem length
(1–1000 chars), writes atomically (`entry.txt.tmp` + `os.replace`), then
re-reads the file and verifies it is byte-identical to the intended poem.
Tested locally twice with `MAKEFUN_OUTPUT_DIR`: exit 0 both runs,
byte-identical output, only `entry.txt` produced.
