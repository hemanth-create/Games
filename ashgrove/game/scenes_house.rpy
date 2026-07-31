# =============================================================================
#  ASHGROVE — IDA'S HOUSE
#
#  The house is the only place you can go where nobody talks back. It exists so
#  a player who alienates all three characters still has a route to `cal` and
#  therefore still has a game -- a design rule worth keeping: never let a player
#  lock themselves out of the story, only out of the warm version of it.
# =============================================================================


label visit_house:

    $ spend_slot()

    scene bg study
    with Dissolve(0.8)

    if day == 1 and once("house_d1"):
        call house_day1 from _hs1
    elif day == 2 and once("house_d2"):
        call house_day2 from _hs2
    elif day == 3 and once("house_d3"):
        call house_day3 from _hs3
    else:
        call house_again from _hs4

    return


# -----------------------------------------------------------------------------

label house_day1:

    "The study is the smallest room and the only warm one. She died in the chair by the window, the solicitor said, which he probably shouldn't have."

    "There's a desk, a chart of the harbour mouth pinned flat under glass, and a shelf of ledgers in a handwriting you are starting to recognise."

    menu:
        "Look at the photographs.":
            "Four of them on the shelf, and only one has a man in it."
            "He's on a slip in bad weather with his hand up against the light, laughing at whoever is holding the camera. On the back, in her writing: {i}C., the Merren, 1981.{/i}"
            $ learn("cal")
            "There are two mugs on the desk drainer. There have been two mugs on that drainer for thirty years, and only one of them has ever been used."

        "Look at the chart under the glass.":
            "It's the harbour mouth, hand-corrected in at least three different inks over what must be decades. The rocks off the north point have been redrawn twice."
            "Somebody has marked a small cross in pencil, out past the mouth, and then rubbed it almost — but not quite — away."
            $ flags.add("saw_the_cross")
            "You can still see where it was. She could too, presumably, every day, for thirty years."

        "Sit in the chair.":
            "You sit in the chair by the window."
            "It faces the harbour mouth. Not the town, not the fire. The mouth."
            $ flags.add("sat_in_chair")
            "You sit there until the light goes, and the whole time you are looking at exactly what she looked at, and you have no idea yet what you are looking for."

    return


# -----------------------------------------------------------------------------

label house_day2:

    "The house is cold in the morning and you can't find the thermostat, and this is somehow the thing that gets to you."

    if knows("cal") or "saw_the_cross" in flags:

        "In the desk drawer there is a bundle of letters addressed to your father. All of them stamped. None of them sent."

        "You read the top one. It's four lines long and it's about the weather and the boat and it ends: {i}I am well. Do not worry about me. I. {/i}"

        "There are eleven of them. One a year, near enough."

        $ flags.add("found_letters")

        "The last one is dated this spring, and it is the only one that says anything else, and what it says is:"

        ida "I have decided to stop writing these and do something useful instead. If it works you will hear about it from a solicitor."

    else:

        "You go through the desk properly. Bills, tide tables, a jar of fifty-pence pieces, and a bundle of letters in the bottom drawer that are addressed to your father and have never been sent."

        "You put them back. You're not ready, and you know you're not ready, and there is something about this house that makes it very hard to pretend otherwise."

        $ flags.add("found_letters")

    return


# -----------------------------------------------------------------------------

label house_day3:

    "The solicitor's number is still on the fridge. The sale closes at nine tomorrow morning and your bus is at eight, which someone has arranged to be convenient and it is not."

    "By the door there is a jar with fifty pence in it."

    "It has been sat there since before you arrived, because she bet herself you'd come, and she settled up in advance."

    if truth_count() >= 4:
        "You stand in the hall holding fifty pence and what you now know, and the two things weigh about the same."
    else:
        "You stand in the hall holding fifty pence and a great many things you never asked anybody."

    "Tomorrow you sign. Or you don't."

    return


# -----------------------------------------------------------------------------

label house_again:

    "You walk around the house. It's a small house. It doesn't take long and there's nothing new in it, and the afternoon goes anyway."

    "Somewhere below, the tide turns."

    return
