# =============================================================================
#  ASHGROVE — ENDINGS
#
#  Three of them, and which one you get is decided entirely by the state you
#  built over nine moves. There is no final choice menu, deliberately: the game
#  has been asking you the question the whole time, one move at a time.
#
#      SELL   -- fewer than 4 pieces. You never find out.
#      KNOW   -- 4+ pieces. You understand her. You still go.
#      STAY   -- her own words, and somebody in this town who wants you here.
# =============================================================================


label ending_router:

    scene bg black
    with Dissolve(2.0)

    # STAY has two roads in, and they are opposites: you got the whole answer
    # and somebody here wants you, or you handed the answer back unopened and
    # somebody here wants you. Both are the same ending because both are the
    # same decision -- that a person in this town matters more than the bus.
    if (knows("her_words") or "left_the_envelope" in flags) and closest() >= 7:
        call ending_stay from _end_a
    elif truth_count() >= 4:
        call ending_know from _end_b
    else:
        call ending_sell from _end_c

    jump epilogue_card


# -----------------------------------------------------------------------------

label ending_sell:

    "The bus goes at eight. You are on it."

    scene bg sea
    with Dissolve(2.0)

    "You sign the papers at a service station outside Tarn, on the bonnet of the solicitor's car, because he drove out to meet you and that was decent of him."

    "The house sells in eleven days to a couple from inland who will use it in August."

    "You go back to your life. It's a fine life."

    scene bg black
    with Dissolve(2.0)

    "Sometimes at work, for no reason, you think about a jar of fifty-pence pieces by a door."

    "You never do find out what she did. There is nobody left to ask who would tell you, and by the time you are old enough to know how to ask properly, Marisol is dead and Wren has moved to Inverness and the boatyard is a car park."

    "Ashgrove is a small town. It keeps things, and then it stops."

    "{i}— SELL —{/i}"

    return


# -----------------------------------------------------------------------------

label ending_know:

    "The bus goes at eight. You are on it."

    scene bg sea
    with Dissolve(2.0)

    "You sign the papers. Of course you sign the papers — you have a flat and a course and a life four hundred miles from here, and a house on a cold coast is not a thing a nineteen-year-old can hold on to."

    "But you sign them differently than you would have on Tuesday."

    scene bg black
    with Dissolve(2.0)

    "At Christmas you tell your father what you found out. Not all of it. The shape of it."

    "He listens the whole way through without saying anything, which is not like him, and at the end he goes out to the garden and stands there for a while in the cold."

    "He doesn't say she was right. He doesn't say she was wrong."

    "He says: {i}nobody ever told me there was only one boat.{/i}"

    "And that is the first true thing anybody in your family has said about Ida Rennick in thirty years, and you are the reason it got said."

    "{i}— KNOW —{/i}"

    return


# -----------------------------------------------------------------------------

label ending_stay:

    "The bus goes at eight."

    "You watch it go from the top of the hill, with your bag still on your shoulder, and then you walk back down."

    scene bg sea
    with Dissolve(2.0)

    "You ring the solicitor at five past nine and tell him you're not signing. He is professionally appalled and privately, you think, quite pleased."

    "You don't know how you're going to afford it. You genuinely do not have an answer to that and you make the call anyway."

    scene bg boatyard
    with Dissolve(1.5)

    "Theo finds you on the slip at eleven with your bag still on your shoulder and looks at you for a long moment."

    t "You missed your bus."

    pc "I did."

    t "..."

    t "That was hers, that. Missing things on purpose and letting people think it was an accident."

    "He goes back under the hull. Then, from underneath, in a voice that is trying very hard to be casual:"

    t "There's a Saturday thing. On the boat. It's not a job, there's no money in it, it's just — it's a Saturday thing."

    t "She did it with me for six years."

    pc "What time?"

    t "Eight."

    pc "All right."

    scene bg black
    with Dissolve(2.5)

    if "left_the_envelope" in flags and not knows("her_words"):
        "He shows you the letter in November, on the anniversary, without being asked. You read it sitting on the blocks under the boat."
        "You find you're glad you waited. It would have been a different thing entirely, read on a bus."

    "In the spring you put the {i}Merren{/i} back in the water. It floats, which surprises everybody including Theo."

    "Marisol comes down to watch and cries in a way she is furious about."

    "The chair in the study still faces the harbour mouth. You leave it that way. You understand now that it wasn't grief — she was watching the one bit of water where she'd once had to be right."

    "You keep the jar by the door. You've started putting fifty pences in it."

    "{i}— STAY —{/i}"

    return


# -----------------------------------------------------------------------------
#  THE CARD
#
#  Shows the player exactly what they missed. This is the single cheapest thing
#  you can build that makes someone press "play again", which is why it's here
#  in a three-day game with nine moves in it.
# -----------------------------------------------------------------------------

label epilogue_card:

    scene bg black

    # `call screen` hands control to the screen and waits for it to Return().
    # The player leaves when they're finished reading, not on a timer.
    call screen ending_summary

    "Ashgrove is nine moves long. You spent them the way you spent them."

    "There are things in this town that nobody has told you yet."

    return


screen ending_summary():

    add Solid("#070a0e")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1180
        padding (56, 48)
        background Solid("#141a22")

        vbox:
            spacing 18

            text "THREE DAYS IN ASHGROVE" style "map_label"

            text "Her story: [truth_count()] of 6" size 34 color "#e8e3d8"

            null height 6

            for key in TRUTH_ORDER:
                if key in truth:
                    text "  ✓  " + TRUTH_TEXT[key] size 23 color "#9dbb86"
                else:
                    text "  ✗  you never found this out" size 23 color "#5a4a4a"

            null height 14

            hbox:
                spacing 44
                text "Marisol [trust['marisol']]/10" size 26 color "#d9a75e"
                text "Theo [trust['theo']]/10" size 26 color "#7fb3c4"
                text "Wren [trust['wren']]/10" size 26 color "#9dbb86"

            null height 4

            if len(told) == 1:
                text "You carried one thing from one person to another. That is how this town gives anything up." size 22 color "#8fa0b0" italic True
            elif told:
                text "You carried [len(told)] things from one person to another. That is how this town gives anything up." size 22 color "#8fa0b0" italic True
            else:
                text "You never once repeated to one of them what another had told you." size 22 color "#8fa0b0" italic True

            null height 16

            textbutton "Leave Ashgrove":
                xalign 1.0
                action Return()
                text_color "#c9bda4"
                text_hover_color "#f0ece2"
                text_size 27
