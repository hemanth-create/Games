# Ashgrove

A small sandbox visual novel, built in [Ren'Py](https://www.renpy.org/) — the
same engine Summertime Saga runs on.

> You're nineteen. Your grandmother Ida just died and left you her house in a
> cold fishing town you've visited maybe twice. The sale closes in three days.
> Everyone here knew her better than you did, and nobody will tell you why your
> family stopped speaking to her thirty years ago.
>
> Each morning a letter arrives. She wrote them before she died and arranged the
> delivery. She knows what you're going to ask, and she's answering in her own
> order, not yours.

![The town map](docs/screenshots/town-map.png)

---

## The idea in one paragraph

Three days, three time slots a day — **nine moves for the whole game**. There
are more scenes than moves, so you physically cannot see everybody. Who you
spend time on *is* the gameplay. Two hidden numbers drive everything: **Trust**
per character (they open up in tiers) and **Truth** (six pieces of what happened
in the storm of 1987). Trust gates Truth, and Truth picks which of three endings
you get. There's no final "choose your ending" menu — the game has been asking
you the question the whole time, one move at a time.

It's a mystery with no villain. The answer is a decision Ida made in ninety
seconds during a storm, and refused to defend for the rest of her life.

---

## Playing it

You need Ren'Py — it's free, and it's the whole toolchain (editor, engine,
Android/PC/Mac export) in one download.

1. Get the SDK: **https://www.renpy.org/latest.html** (~150 MB)
2. Unzip it anywhere and run `renpy.sh` (Linux/Mac) or `renpy.exe` (Windows)
3. In the launcher, click **Preferences → Projects Directory** and point it at
   the folder containing this repo
4. `ashgrove` appears in the project list. Select it, click **Launch Project**

A full playthrough is about twenty minutes. It's meant to be replayed — you'll
finish your first run with roughly four of the six pieces.

---

## Reading the code

Everything lives in `ashgrove/game/`. Files are listed here in the order worth
reading them.

| File | What's in it |
|---|---|
| `00_core.rpy` | **Start here.** All game state, the rules that change it, and the placeholder art. About 100 lines of actual logic. |
| `script.rpy` | The main loop. The entire shape of the game is ~40 lines: read letter → take three moves → sleep → repeat → ending. |
| `world.rpy` | The four locations (as *data*, not hand-written buttons), the town map screen, and the journal. |
| `characters.rpy` | Who speaks, and what colour their name is. |
| `letters.rpy` | Ida's three letters. These are the tutorial — each one points at the person worth a move that day. |
| `scenes_marisol.rpy` | The café. Warm immediately, honest almost never. |
| `scenes_theo.rpy` | The boatyard. Hostile early, holds the last piece. |
| `scenes_wren.rpy` | The archive. Gates on *precision* rather than warmth. |
| `scenes_house.rpy` | Ida's house. The only place nobody talks back. |
| `endings.rpy` | Three endings and the summary card. |
| `testcases.rpy` | Plays the whole game by itself. See below. |

Files starting `gui.rpy`, `screens.rpy`, `options.rpy` came with Ren'Py. You
mostly won't touch them; `options.rpy` is where the game's name and window size
live.

### The one design rule everything follows

**Content is data, engine is code.** Adding a fifth location is one entry in the
`LOCATIONS` list in `world.rpy` plus one label in a scene file — the map screen,
the main loop, and the day system don't change at all. Same for a fourth
character, or a fourth day. Nothing here needs rewriting to grow.

---

## Changing things

**Add a location.** Add a dict to `LOCATIONS` in `world.rpy` with an `id` like
`visit_chandlery`, then write a `label visit_chandlery:` that calls
`$ spend_slot()` and plays a scene. That's it — it appears on the map.

**Add a day.** Bump `LAST_DAY` in `00_core.rpy`, add `label letter_day_4:`, and
add a `day == 4` branch to each location. `script.rpy` builds the letter label
from the day number, so it picks it up with no change.

**Add a piece of the mystery.** Add a tuple to `TRUTH_PIECES` in `00_core.rpy`
and call `$ learn("your_key")` wherever it's found. The journal, the counters
and the ending card all read from that list.

**Change how someone feels.** `$ bond("theo", 2)`. Gate on it with
`if liking("theo") >= 7:`.

### Swapping in real art

Right now every background and character is a coloured rectangle generated in
code, at the bottom of `00_core.rpy`. That's deliberate. To use real art, delete
one line and write:

```renpy
image bg harbour = "images/harbour.png"
```

Nothing else in the game changes, because the story only ever says
`scene bg harbour` — it doesn't care whether that's a painting or a rectangle.

---

## The automated test

Ren'Py can play its own game. This runs a full path from the main menu to an
ending with nobody at the keyboard:

```bash
renpy.sh . test default
```

It passes if it reaches the ending without an exception. Set `ASHGROVE_SHOTS` to
a directory and it also writes screenshots as it goes:

```bash
ASHGROVE_SHOTS=./shots renpy.sh . test default
```

On a headless machine, wrap it: `xvfb-run -a renpy.sh . test default`.

The header comment in `testcases.rpy` documents three traps that cost real time,
including a genuine bug in Ren'Py 8.4.1's own test framework (it calls
`random.randrange()` with a float, which Python 3.12 rejects) that the file
patches around at test scope only.

---

## Screenshots

| | |
|---|---|
| ![Choice](docs/screenshots/choice.png) | ![Journal](docs/screenshots/journal.png) |

![Ending](docs/screenshots/ending.png)

---

## Current scope

Built and working: the day/slot clock, the town map, trust and truth tracking,
branching dialogue with choices that matter, three characters with three days of
content each, the journal, three endings, saves and load (free from Ren'Py), and
the automated smoke test.

Deliberately not built yet: real art, sound, minigames, and days 4–7. The
architecture has room for all of them; they're content, not engineering.

Roughly 5,100 words of script across 360 dialogue blocks.
