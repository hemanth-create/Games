# =============================================================================
#  ASHGROVE — THE TOWN
#
#  The map the player spends the game inside, and the journal that tracks what
#  they've pieced together.
#
#  Note how the four locations are *data* (a plain list of dictionaries) rather
#  than four hand-written buttons. Adding a fifth location is one entry in this
#  list plus one label in a scene file. Nothing here needs rewriting. That is
#  the difference between a game that grows and a game that fights you.
# =============================================================================

init -5 python:

    LOCATIONS = [
        {
            "id": "visit_house",
            "name": "Ida's House",
            "sub": "Her study. Her things. Still smells like her.",
            "color": "#2b3646",
        },
        {
            "id": "visit_harbour",
            "name": "The Gull & Anchor",
            "sub": "Marisol's café. Warm, and always open too late.",
            "color": "#463c2b",
        },
        {
            "id": "visit_boatyard",
            "name": "The Boatyard",
            "sub": "Theo. And a hull he's never once put in the water.",
            "color": "#2b4143",
        },
        {
            "id": "visit_library",
            "name": "Ashgrove Archive",
            "sub": "Wren. Every record this town ever kept.",
            "color": "#333650",
        },
    ]


# -----------------------------------------------------------------------------
#  Styles for the map. Kept together so the look is easy to change in one place.
# -----------------------------------------------------------------------------

## Sizes are tuned for the project's 1280x720 window. If you raise the
## resolution in gui.rpy, scale these with it.

style map_title is default:
    color "#f0ece2"
    size 48

style map_sub is default:
    color "#8fa0b0"
    size 23

style map_place is default:
    color "#f0ece2"
    size 27

style map_place_sub is default:
    color "#aab6c2"
    size 18

style map_label is default:
    color "#8fa0b0"
    size 18


# -----------------------------------------------------------------------------
#  THE TOWN MAP
#
#  This screen doesn't *do* anything -- it returns a string, and the main loop
#  in script.rpy decides what that means. Screens that only report the player's
#  choice, instead of acting on it, are far easier to reason about later.
# -----------------------------------------------------------------------------

screen town_map():

    tag menu

    add "bg sea"
    add Solid("#0a0e13e0")

    # ---- Heading: where you are in the three days ----
    vbox:
        xpos 72
        ypos 44
        spacing 3

        text "ASHGROVE" style "map_title"
        text "Day [day] of 3 — [SLOT_NAMES[slot]]" style "map_sub"
        text "[moves_left()] moves left before the sale closes." style "map_label"

    # ---- Where to go ----
    vbox:
        xpos 72
        ypos 178
        spacing 10

        for loc in LOCATIONS:
            button:
                action Return(loc["id"])
                xsize 580
                padding (22, 13)
                background Solid(loc["color"])
                hover_background Solid("#55677d")
                vbox:
                    spacing 2
                    text loc["name"] style "map_place"
                    text loc["sub"] style "map_place_sub"

    # ---- Who is warming to you ----
    frame:
        xpos 688
        ypos 178
        xsize 384
        padding (22, 18)
        background Solid("#141a22e6")

        vbox:
            spacing 11
            text "THE PEOPLE HERE" style "map_label"

            for key, name in [("marisol", "Marisol"), ("theo", "Theo"), ("wren", "Wren")]:
                vbox:
                    spacing 3
                    hbox:
                        xsize 336
                        text name color "#e8e3d8" size 21
                        text "[trust[key]]/10" xalign 1.0 color "#8fa0b0" size 19
                    bar:
                        value trust[key]
                        range 10
                        xsize 336
                        ysize 7
                        left_bar Solid("#7f9ab5")
                        right_bar Solid("#2a323c")
                        thumb None

            null height 4

            textbutton "Her story — [truth_count()] of 6":
                action Show("journal")
                text_color "#c9bda4"
                text_hover_color "#f0ece2"
                text_size 21


# -----------------------------------------------------------------------------
#  THE JOURNAL
#
#  Shows what you've worked out, and -- just as importantly -- how much you
#  haven't. The blank lines are the reason to keep playing.
# -----------------------------------------------------------------------------

screen journal():

    modal True

    add Solid("#070a0ef7")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1180
        padding (56, 48)
        background Solid("#141a22")

        vbox:
            spacing 20

            text "WHAT I KNOW ABOUT MY GRANDMOTHER" style "map_label"

            for i, key in enumerate(TRUTH_ORDER):
                if key in truth:
                    text "[i+1].  " + TRUTH_TEXT[key] size 26 color "#e8e3d8"
                else:
                    text "[i+1].  —" size 26 color "#3f4a57"

            null height 12

            if truth_count() >= len(TRUTH_ORDER):
                text "All of it. Every piece." size 23 color "#c9bda4" italic True
            else:
                text "Some of this she wanted you to find. Some of it she didn't." size 23 color "#6d7a88" italic True

            null height 10

            textbutton "Close":
                xalign 1.0
                action Hide("journal")
                text_color "#aab6c2"
                text_hover_color "#f0ece2"
                text_size 25
