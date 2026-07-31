# =============================================================================
#  ASHGROVE — CHARACTERS
#
#  A Character is just a name and a look for the dialogue box. Once defined,
#  the short name on the left becomes a keyword you can write dialogue with:
#
#      m "Sit down. You look like your father."
#
#  `define` (not `default`) because these never change during play.
# =============================================================================

define m = Character(
    "Marisol",
    color="#d9a75e",
    what_color="#e8e3d8",
)

define t = Character(
    "Theo",
    color="#7fb3c4",
    what_color="#e8e3d8",
)

define w = Character(
    "Wren",
    color="#9dbb86",
    what_color="#e8e3d8",
)

# Ida is dead before the game starts. She only ever speaks in letters, so her
# lines are italic -- the player should always know they are reading, not
# hearing. Small touches like this do more for atmosphere than art does.
define ida = Character(
    "Ida",
    color="#c9bda4",
    what_color="#cfc7b6",
    what_italic=True,
)

# The player character. Unnamed on purpose: you are the one person in Ashgrove
# nobody has a story about yet.
define pc = Character(
    "You",
    color="#b9c4d0",
    what_color="#e8e3d8",
)
