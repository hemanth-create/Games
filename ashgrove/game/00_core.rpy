# =============================================================================
#  ASHGROVE — CORE
#  Game state, the rules that move it, and the placeholder art.
#
#  Read this file first. Everything else in the project leans on it.
#  Ren'Py runs any file ending in .rpy, so the "00_" prefix is only here to
#  remind *you* that this is the foundation. It has no effect on load order --
#  that is controlled by the `init` priority numbers you see below.
# =============================================================================


# -----------------------------------------------------------------------------
#  1. THE STATE
#
#  `default` declares a variable that belongs to the save file. Ren'Py will
#  store it when the player saves and restore it when they load. Anything the
#  player can change should be a `default`.
#
#  (A `define` -- used later for characters -- is the opposite: fixed at startup,
#  never saved, never changed. If it can't change, use `define`.)
# -----------------------------------------------------------------------------

default day = 1                 # 1, 2 or 3. The sale closes at the end of day 3.
default slot = 0                # 0 = Morning, 1 = Afternoon, 2 = Evening.

# How much each person has opened up to you. 0 to 10.
default trust = {"marisol": 0, "theo": 0, "wren": 0}

# Which pieces of the 1987 story you have uncovered. A `set` holds each item
# only once, so learning something twice is harmless -- that saves us a pile of
# "have I already got this?" checks later on.
default truth = set()

# Scene ids already played, so a second visit in the same day doesn't repeat.
default seen = set()

# Small remembered choices that change how people speak to you later.
default flags = set()

# What you have repeated, and to whom. Ashgrove's core mechanic: a fact you
# learned from one person is a thing you can spend on another. Knowing is only
# half of it -- carrying it across town is the move.
default told = set()


# -----------------------------------------------------------------------------
#  2. THE RULES
#
#  `init python` runs once at startup, before the story begins. Functions
#  defined here can be called from anywhere in the game.
#
#  The -5 is a priority: lower numbers run earlier. This block is at -5 so the
#  art helpers below are ready before any `image` statement tries to use them.
# -----------------------------------------------------------------------------

init -5 python:

    SLOT_NAMES = ["Morning", "Afternoon", "Evening"]
    SLOTS_PER_DAY = 3
    LAST_DAY = 3

    # The six pieces of what happened. The key is what the code uses; the value
    # is what the player reads in their journal.
    TRUTH_PIECES = [
        ("harbourmaster", "Ida was Ashgrove's harbourmaster. She had the job in 1987."),
        ("the_storm",    "November 1987: a storm took two boats outside the harbour mouth."),
        ("cal",          "Cal was Ida's husband. He was on one of those two boats."),
        ("one_boat",     "Ashgrove had one rescue launch. In that sea it could make one run."),
        ("she_chose",    "She sent the launch to the other boat. To four people she'd never met."),
        ("her_words",    "Why she did it, in her own handwriting. She never once explained it aloud."),
    ]

    TRUTH_TEXT = dict(TRUTH_PIECES)
    TRUTH_ORDER = [key for key, _ in TRUTH_PIECES]

    def bond(who, amount):
        """Move someone's trust up or down, clamped to 0-10."""
        before = store.trust[who]
        store.trust[who] = max(0, min(10, before + amount))
        return store.trust[who] - before

    def liking(who):
        """How much this person trusts you right now."""
        return store.trust[who]

    def closest():
        """The highest trust score in the game. Decides one of the endings."""
        return max(store.trust.values())

    def learn(piece):
        """
        Record a piece of the story. Returns True only the first time, so a
        scene can say "that lands differently" without repeating itself.
        """
        if piece in store.truth:
            return False
        store.truth.add(piece)
        renpy.notify("Your grandmother's story: %d of %d" % (len(store.truth), len(TRUTH_PIECES)))
        return True

    def knows(*pieces):
        """True only if every named piece has been discovered."""
        return all(p in store.truth for p in pieces)

    def tell(who, piece):
        """
        Repeat something you know to somebody who doesn't. Returns True the
        first time, so a scene can play the full version once and a shorter
        acknowledgement afterwards.

        This is what makes the three characters one investigation instead of
        three separate conversations. Wren will hand you a document Marisol
        cannot argue with; Marisol will say a thing out loud that finally buys
        you Theo's envelope. None of them will do it unprompted.
        """
        key = "%s:%s" % (who, piece)
        if key in store.told:
            return False
        store.told.add(key)
        return True

    def has_told(who, piece):
        return ("%s:%s" % (who, piece)) in store.told

    def truth_count():
        return len(store.truth)

    def once(scene_id):
        """
        True the first time it is asked about a given scene, False afterwards.
        Lets a location play its real content once, then a shorter beat.
        """
        if scene_id in store.seen:
            return False
        store.seen.add(scene_id)
        return True

    def spend_slot():
        """Burn one of the nine moves in the game."""
        store.slot += 1

    def slot_name():
        return SLOT_NAMES[min(store.slot, SLOTS_PER_DAY - 1)]

    def moves_left():
        """Total moves remaining in the whole game, not just today."""
        today = SLOTS_PER_DAY - store.slot
        return today + (LAST_DAY - store.day) * SLOTS_PER_DAY


# -----------------------------------------------------------------------------
#  3. THE ART
#
#  There isn't any yet, and that is on purpose.
#
#  Every background and character below is generated from a colour, in code.
#  When you have real art, you delete a line here and write, for example:
#
#      image bg harbour = "images/harbour.png"
#
#  and nothing else in the entire game has to change. That is the whole point
#  of keeping art behind a name: the story says `show marisol`, and it does not
#  care whether that resolves to a rectangle or a finished painting.
# -----------------------------------------------------------------------------

init -5 python:

    def flat_bg(color, caption):
        """A plain coloured backdrop with the location name set faintly into it."""
        w, h = config.screen_width, config.screen_height
        return Composite(
            (w, h),
            (0, 0), Solid(color),
            (0, 0), Solid("#0000001a", xysize=(w, h)),
            (64, h - 132), Text(caption, size=40, color="#ffffff26", font=gui.name_text_font),
        )

    def flat_sprite(color):
        """A stand-in figure: a soft column of colour where a person will go."""
        h = int(config.screen_height * 0.74)
        w = int(h * 0.42)
        return Composite(
            (w, h),
            (0, 0), Solid(color, xysize=(w, h)),
            (0, 0), Solid("#ffffff10", xysize=(w, int(h * 0.22))),
        )


# Backgrounds. Cold blues for the town, warmer light only where people are.
image bg house    = flat_bg("#1b2330", "IDA'S HOUSE")
image bg study    = flat_bg("#241f27", "THE STUDY")
image bg harbour  = flat_bg("#2b2a22", "THE GULL & ANCHOR")
image bg boatyard = flat_bg("#1e2a2b", "THE BOATYARD")
image bg library  = flat_bg("#232430", "ASHGROVE ARCHIVE")
image bg sea      = flat_bg("#161d26", "THE HARBOUR MOUTH")
image bg black    = Solid("#000000")

# Stand-in figures.
image marisol = flat_sprite("#8a6a3d")
image theo    = flat_sprite("#3f5f6b")
image wren    = flat_sprite("#4d5a45")
