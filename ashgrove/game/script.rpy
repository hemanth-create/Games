# =============================================================================
#  ASHGROVE — MAIN LOOP
#
#  The shape of the whole game is in this one file, and it is about forty lines:
#
#      each day  ->  read Ida's letter
#                    take three moves
#                    sleep
#      after day 3 -> whichever ending you earned
#
#  Everything else in the project is content hanging off that skeleton.
# =============================================================================


label start:

    scene bg black
    with Dissolve(1.5)

    "The bus drops you at the top of the hill because the road down to Ashgrove is too narrow for it, and always has been."

    "You walk the last half mile with your bag on your shoulder. It's October. The sea is somewhere below you, loud and invisible."

    scene bg house
    with Dissolve(2.0)

    "Her house is the second-to-last one before the water."

    "You have a key, an envelope from a solicitor, and three days before the sale goes through on Friday."

    pc "..."

    "You met her four times. You are nineteen years old and you met your grandmother four times, and now you own her house."

    "There is a letter on the mat. It has today's date on it, in her handwriting."

    jump day_start


# -----------------------------------------------------------------------------
#  ONE DAY
# -----------------------------------------------------------------------------

label day_start:

    $ slot = 0

    # Builds the label name from the day number: "letter_day_1", and so on.
    # Add a day 4 and it is picked up with no change to this line.
    call expression "letter_day_%d" % day from _daily_letter

    jump town_loop


label town_loop:

    # Out of moves? The day is over.
    if slot >= SLOTS_PER_DAY:
        jump day_end

    # The map hands back a label name. This loop doesn't know or care which.
    $ _where = renpy.call_screen("town_map")

    call expression _where from _travel

    jump town_loop


label day_end:

    scene bg house
    with Dissolve(1.5)

    if day == 1:
        "You sleep badly in a bed that isn't yours, in a house that is."
    elif day == 2:
        "Two days gone. The solicitor's number is on the fridge and you haven't rung it."

    if day >= LAST_DAY:
        jump ending_router

    $ day += 1

    jump day_start
