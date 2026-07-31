# =============================================================================
#  ASHGROVE — AUTOMATED SMOKE TEST
#
#  Ren'Py can play its own game. This drives a full path from the main menu to
#  an ending with nobody touching the keyboard, so you can prove the game still
#  runs after a change without playing twenty minutes of it yourself.
#
#      renpy.sh . test default
#
#  Set ASHGROVE_SHOTS to a directory and it writes screenshots as it goes.
#  Leave it unset and it's a pure pass/fail check.
#
#  ---------------------------------------------------------------------------
#  Two things about Ren'Py's test framework that are worth knowing up front,
#  because both of them cost me an hour:
#
#  1. A bare `click` needs a "default focus" -- a widget covering the screen.
#     Ordinary dialogue doesn't have one, so a bare click lands in dead space
#     and nothing advances. Instead we let auto-forward mode advance dialogue,
#     and only ever click things by name.
#
#  2. A click or move *with a pattern* politely waits for that widget to exist
#     before acting. That makes it a synchronisation point for free:
#     `move (0.5, 0.5) pattern "Ida's House"` means "wait until the town map is
#     up, then hover its centre". No sleeps, no guessed durations.
#
#     Mind the argument order: `move` takes a POSITION first and the pattern
#     only via the `pattern` keyword. Writing `move "Ida's House"` parses that
#     string as the position and fails deep inside the engine.
# =============================================================================

init python:

    # NOTE, and this one costs people an afternoon:
    #
    # Never write a bare `import renpy.something` at init scope in Ren'Py.
    # The store's `renpy` is a curated namespace of engine functions, NOT the
    # real package -- and an import statement rebinds the name, which quietly
    # breaks the engine's own startup. Keep every import inside a function,
    # where it is local and harmless. Both functions below do that.

    def _relax_test_timeout(seconds=300.0):
        """
        How long a test statement may go without progress before Ren'Py calls
        it stuck. The default 5s isn't enough to cross a whole letter.
        """
        import sys
        testast = sys.modules.get("renpy.test.testast")
        if testast is not None:
            testast._test.timeout = seconds
            testast._test.transition_timeout = 60.0

    def _patch_renpy_test_focus():
        """
        Work around a bug in Ren'Py 8.4.1's own test framework.

        testfocus.find_position() picks a random point inside a widget with
        `random.randrange(f.x, int(f.x + f.w))`. It rounds the upper bound but
        not the lower one, and f.x is frequently a float -- Python 3.12 refuses
        floats in randrange, so the engine crashes on any click whose first
        guessed point misses its target.

        This is an exact copy of the original with the bounds rounded. It runs
        only during automated tests; the game itself never touches it.
        """
        import sys, random

        tf = sys.modules.get("renpy.test.testfocus")
        if tf is None or getattr(tf, "_ashgrove_patched", False):
            return

        def find_position(f, position):
            rp = tf.renpy
            posx, posy = position

            if rp.test.testmouse.mouse_pos is not None:
                x, y = rp.test.testmouse.mouse_pos
            else:
                x = random.randrange(rp.config.screen_width)
                y = random.randrange(rp.config.screen_height)

            if f is None:
                return (
                    tf.relative_position(x, posx, rp.config.screen_width),
                    tf.relative_position(y, posy, rp.config.screen_height),
                )

            orig_f = f

            if f.x is None:
                f = f.copy()
                f.x = 0
                f.y = 0
                f.w = rp.config.screen_width
                f.h = rp.config.screen_height

            x = tf.relative_position(x, posx, f.w) + f.x
            y = tf.relative_position(y, posy, f.h) + f.y

            # The fix: integer bounds, computed once.
            x0, x1 = int(f.x), max(int(f.x + f.w), int(f.x) + 1)
            y0, y1 = int(f.y), max(int(f.y + f.h), int(f.y) + 1)

            for _i in range(100):
                x = int(x)
                y = int(y)

                nf = rp.display.render.focus_at_point(x, y)

                if nf is None:
                    if orig_f.x is None:
                        return x, y
                elif (nf.widget == f.widget) and (nf.arg == f.arg):
                    return x, y

                x = random.randrange(x0, x1)
                y = random.randrange(y0, y1)

            raise Exception("Could not locate the displayable.")

        tf.find_position = find_position
        tf._ashgrove_patched = True

    def shot(name):
        """Save a screenshot, but only if someone asked for screenshots."""
        import os
        directory = os.environ.get("ASHGROVE_SHOTS")
        if not directory:
            return
        if not os.path.exists(directory):
            os.makedirs(directory)
        renpy.screenshot(os.path.join(directory, name))


testcase default:

    $ _patch_renpy_test_focus()
    $ _relax_test_timeout()

    # Instant text, no transitions, and auto-forward on -- otherwise a full
    # playthrough of 5,000 words takes as long as it takes a human.
    # Note afm_time must be non-zero: zero switches auto-forward off entirely.
    $ preferences.text_cps = 0
    $ preferences.transitions = 0
    $ preferences.afm_time = 0.05
    $ preferences.afm_enable = True

    pause 1.0
    $ shot("01_title.png")
    "Start"

    # ---- DAY 1 ---------------------------------------------------------
    # Waiting on the map button proves the cold open and letter 1 both ran.
    move (0.5, 0.5) pattern "Ida's House"
    pause 0.8
    $ shot("02_town_map.png")

    # Move 1 — the cafe. Stop on the choice so we can see it.
    "The Gull & Anchor"
    move (0.5, 0.5) pattern "Tell her who you are first"
    pause 0.6
    $ shot("03_marisol_choice.png")
    "Tell her who you are first"

    # Move 2 — the archive, asking Wren the precise question.
    move (0.5, 0.5) pattern "Ashgrove Archive"
    "Ashgrove Archive"
    move (0.5, 0.5) pattern "official positions"
    pause 0.6
    $ shot("04_wren_choice.png")
    "official positions"

    # The journal is free — it doesn't cost a move.
    move (0.5, 0.5) pattern "Her story"
    pause 0.6
    $ shot("05_map_progress.png")
    "Her story"
    pause 0.8
    $ shot("06_journal.png")
    "Close"

    # Move 3 — the house. Finding the photograph is the other route to `cal`.
    move (0.5, 0.5) pattern "Ida's House"
    "Ida's House"
    move (0.5, 0.5) pattern "Look at the photographs"
    pause 0.5
    "Look at the photographs"

    # ---- DAY 2 ---------------------------------------------------------
    # From here the run is a deliberate demonstration of the core mechanic:
    # every choice below is an option that only exists because of something
    # learned somewhere else. If a gate breaks, the pattern won't be on screen
    # and the test fails rather than quietly picking a different line.

    # Wren: the log, unlocked by knowing she was harbourmaster (day 1).
    move (0.5, 0.5) pattern "Ashgrove Archive"
    pause 0.6
    $ shot("07_day2.png")
    "Ashgrove Archive"
    move (0.5, 0.5) pattern "harbourmaster's log, November"
    pause 0.6
    $ shot("08_knowledge_gate.png")
    "harbourmaster's log, November"

    # Marisol: carrying Wren's document to the café is what stops her deflecting.
    move (0.5, 0.5) pattern "The Gull & Anchor"
    "The Gull & Anchor"
    move (0.5, 0.5) pattern "Tell her Wren showed you"
    "Tell her Wren showed you"

    # Theo: opens up once you know who Cal was.
    move (0.5, 0.5) pattern "The Boatyard"
    "The Boatyard"
    move (0.5, 0.5) pattern "know who Cal was"
    "know who Cal was"

    # ---- DAY 3 ---------------------------------------------------------
    # Wren -> Marisol -> Theo, each one spending what the last one gave.
    move (0.5, 0.5) pattern "Ashgrove Archive"
    pause 0.6
    $ shot("09_day3.png")
    "Ashgrove Archive"
    move (0.5, 0.5) pattern "launch readiness records"
    "launch readiness records"

    move (0.5, 0.5) pattern "The Gull & Anchor"
    "The Gull & Anchor"
    move (0.5, 0.5) pattern "which boat the launch went to"
    "which boat the launch went to"

    # The payoff: Theo's envelope, bought with Marisol's account rather than
    # with trust he was never given.
    move (0.5, 0.5) pattern "The Boatyard"
    "The Boatyard"
    move (0.5, 0.5) pattern "what Marisol said about the four"
    "what Marisol said about the four"

    # ---- ENDING ---------------------------------------------------------
    # Chaining all three characters collects 6 of 6 and earns the STAY ending.
    # Reaching it proves every knowledge gate in the game fired in order.
    move (0.5, 0.5) pattern "Leave Ashgrove"
    pause 1.2
    $ shot("10_ending.png")
    "Leave Ashgrove"
    pause 1.0
