# =============================================================================
#  ASHGROVE — THE BOATYARD  (Theo)
#
#  Theo is the inverse of Marisol: hostile early, and the only person holding
#  the last piece. He starts at 0, he starts angry, and 7 trust takes deliberate
#  choices on all three days.
#
#  Or it doesn't. The other road to his envelope is to arrive already carrying
#  what Marisol said out loud -- which itself needs Wren's document first. That
#  is the spine of the game: the hardest thing to get is reachable either by
#  earning one person completely, or by carrying the other two across town to
#  him. Both are legitimate. They end differently.
# =============================================================================


label visit_boatyard:

    $ spend_slot()

    scene bg boatyard
    with Dissolve(0.8)
    show theo at left
    with dissolve

    if day == 1 and once("yard_d1"):
        call yard_day1 from _y1
    elif day == 2 and once("yard_d2"):
        call yard_day2 from _y2
    elif day == 3 and once("yard_d3"):
        call yard_day3 from _y3
    else:
        call yard_again from _y4

    hide theo
    return


# -----------------------------------------------------------------------------

label yard_day1:

    "The boatyard is three sheds and a slip. There's a hull up on blocks under a tarpaulin, and a lad about your age underneath it doing something to the keel."

    "He doesn't come out."

    t "Café's up the hill."

    pc "I'm not looking for the café."

    t "Then you're lost twice."

    "He slides out. Sees you. Something happens behind his eyes and it is not friendly."

    t "Right. You're the grandson."

    pc "How did you —"

    t "Whole town's known for a week. You're the one who gets the house."

    menu:
        "\"I didn't ask for the house.\"":
            $ bond("theo", 2)
            $ flags.add("honest_theo")
            pc "I didn't ask for it. I got a letter from a solicitor and a set of keys and I've met her four times in my life."
            "He wipes his hands on a rag for longer than the job needs."
            t "Four."
            pc "Four."
            t "..."
            t "That's worse, actually. I thought you were going to say you were close."
            "He goes back under the hull. But he talks from under there, which is not nothing."
            t "She fixed this boat with me. Every Saturday for six years. That's whose house you've got."

        "\"It's my grandmother's house.\"":
            $ bond("theo", -1)
            pc "It's my grandmother's house. I don't think I have to justify that to you."
            t "No. You don't."
            "He goes back under the hull and does not come out again, and after a while you understand that this is him waiting for you to leave."
            t "Mind the slip on your way out. It's slick."

        "Say nothing. Look at the boat.":
            $ bond("theo", 1)
            "You don't answer. You look at the hull instead — at the new wood scarfed into the old, six or seven repairs, all of them done properly and none of them done quickly."
            "He watches you look at it."
            t "You know boats?"
            pc "No."
            t "No. Course not."
            "But some of the edge has gone out of him."
            t "It's called the {i}Merren{/i}. Second one of that name."
            "He says it like a test. You don't know enough yet to pass it."

    return


# -----------------------------------------------------------------------------

label yard_day2:

    "He's on the slip with a mug, watching the tide come in. He doesn't get up, but he does move over."

    t "Sit down or don't."

    menu:

        "Tell him you know who Cal was." if knows("cal"):

            $ tell("theo", "cal")

            pc "The boat's called the {i}Merren{/i} because that was your grandfather's — sorry. Because that was Cal's boat."

            t "He wasn't my grandfather."

            pc "No. I know. That's what I'm saying — he was mine, and I found that out on Tuesday from a photograph, and you've known it your whole life."

            "Theo looks at the water for a while."

            t "Aye."

            t "That's the first thing you've said that wasn't a question."

            $ bond("theo", 3)

            "He drinks his tea."

            t "She never called him Cal to me. Always {i}your grandfather{/i}, when she was teaching me something on this boat. Took me years to work out she was doing it on purpose."

            t "She was giving me one. Since mine had gone to Aberdeen."

            "The tide comes up the slip."

            t "She left me something. About all that. Told me not to open it and I haven't."

            $ flags.add("knows_about_envelope")

            t "And before you ask — no. Not because you're you. Because I've had it a year and I've not earned opening it myself yet."

        "Ask him what Ida was to him.":

            "You sit down."

            t "You been to Wren yet?"

            pc "Yesterday."

            t "Good. She's the only one in this town who'll give you a thing without making you feel like you've had a favour off her."

            "He drinks his tea."

            t "Ida taught me to read charts on this slip. I was eleven. My dad had gone to Aberdeen and not come back and she just — turned up. Every Saturday. Didn't ask me if I wanted it."

            pc "That sounds like her."

            t "You wouldn't know."

            "It's flat, not cruel. He's correcting a fact."

            t "Sorry. That's — you're right, it does sound like her. That's exactly what she was like."

            $ bond("theo", 2)

        "Ask why he thinks he deserves the house more than you.":

            pc "Say it, then. You think it should have been yours."

            "He puts the mug down very carefully on the slip, which is worse than if he'd thrown it."

            t "No. I don't."

            t "That's the bit you've got wrong and you've had it wrong since Tuesday."

            t "I don't want the house. I want somebody to have wanted it. And you turned up with a bag and a bus ticket home and you've been counting the days since you got here."

            "That is true and there is nothing you can put against it."

            t "She waited thirty years for one of you. Any of you. And she got a lad who's selling on Friday."

            $ bond("theo", -2)
            $ flags.add("challenged_theo")

            "He picks the mug back up."

            t "Right. Said it. Feel worse, oddly."

            "You have not learned one thing about 1987 and you have learned a great deal about Theo, which is not the same and is not nothing."

        "Say nothing. Watch the tide with him.":

            "You sit down on the cold slip and you don't say anything at all."

            "It takes about ten minutes before he stops bracing for a question."

            t "..."

            t "She used to do this. Sit here and not talk. I thought for years she was just tired."

            $ bond("theo", 3)

            t "Took me till about twenty to work out she was giving me somewhere to be."

            "The tide comes in over the bottom of the slip and neither of you moves your feet in time, and both of you get wet, and he laughs — once, badly, like it's out of practice."

    return


# -----------------------------------------------------------------------------
#  Day 3. The envelope. Two roads in, and they are not the same road:
#
#    - Earn him completely (trust 7) and he gives it to you because he wants to.
#    - Bring him what Marisol said and he gives it to you because you have
#      something he needs more than he needs to keep it.
#
#  The second requires the full chain: Wren's document -> Marisol's account ->
#  here. It works at any trust level, which is the point.
# -----------------------------------------------------------------------------

label yard_day3:

    "He's not working. That's the first thing you notice. He's sat on the blocks under the {i}Merren{/i} with an envelope in his hands, and it is a very old envelope."

    t "I opened it last night."

    pc "..."

    menu:

        "Tell him what Marisol said about the four." if knows("she_chose"):

            $ tell("theo", "she_chose")

            pc "Marisol was stood next to her in the harbour office. She says Ida sent the launch to the charter. To the four off Tarn."

            pc "Not to Cal."

            "Theo does not move for a long moment."

            t "Say that again."

            pc "She sent it to the four."

            t "..."

            t "A year I've had this. A year, and I couldn't open it, because I thought if I opened it I'd find out she was — "

            "He stops."

            pc "Cold."

            t "Aye."

            t "And now you've come down here on your last day and told me she said it out loud, in front of Mari, in the room, while it was happening."

            "He turns the envelope over in his hands."

            t "That's not a cold woman. That's a woman who knew exactly what she was doing and did it anyway."

            t "Right. Then you should have this, because you're the one that went and got it."

            "He hands it to you. You have to take it carefully because the fold has almost worn through."

            $ learn("her_words")
            $ bond("theo", 4)

            call ida_last_letter from _ida_letter_a

            t "She'd have liked that. You going round the three of us and putting it back together."

            t "That's what she did with a chart when the tide had shifted. Never trusted one source. Never once."

        "Ask him for the envelope." if liking("theo") >= 7:

            t "She wrote it about a month before. Handwriting's gone all over the place."

            "He turns it over a few times. Doesn't open it again — he doesn't need to."

            t "You know what she did. With the launch."

            if knows("she_chose"):
                pc "I know."
            else:
                pc "Not all of it. I know enough to know it wasn't simple."

            t "Then you know what everyone got told. Cold woman, made a hard call, four strangers over her own husband."

            t "That's not what it says."

            "He hands it to you. You have to take it carefully because the fold has almost worn through."

            $ learn("her_words")
            $ bond("theo", 2)

            call ida_last_letter from _ida_letter_b

            "Neither of you says anything for a while. The tide comes up the slip."

            t "Thirty years, and the thing she couldn't live with wasn't that she got it wrong."

            t "It's that she got it right."

        "Tell him he should keep it.":

            pc "Don't. It's yours — she gave it to you, and I'm on a bus in the morning."

            "He looks at you like you've said something in a foreign language he half recognises."

            t "You came down here to ask me for it."

            pc "I did. I've changed my mind."

            t "..."

            "He puts the envelope inside his jacket, and something about his shoulders comes down about an inch."

            $ bond("theo", 5)
            $ flags.add("left_the_envelope")

            t "Right."

            t "Right, well — that's the first thing anybody in your family's ever left in this town instead of taking out of it."

            t "There's a Saturday thing. On the boat. It's not a job, there's no money in it. She did it with me for six years."

            t "Eight o'clock. If you're not on that bus."

        "Ask what she was like on a Saturday.":

            "He doesn't answer for a while. Then he puts the envelope down on the blocks, face down, and starts talking."

            t "Bossy. Genuinely awful to work with. Never once said well done, said {i}that'll do{/i} and that was the top mark available."

            t "Brought sandwiches and ate all of them herself."

            "You are both laughing, which is not what you came down here for."

            $ bond("theo", 3)

            t "She'd sit at the bow end about four o'clock and look out at the mouth. Every week. I thought that was just where you look."

            t "It's not, though, is it. I worked that out about a year ago."

            "He picks the envelope back up, but he doesn't put it away."

            t "Come back before your bus if you can. I might have got braver."

            "You have one day and no moves left, and both of you know it."

    return


# -----------------------------------------------------------------------------
#  Ida's last letter, shared by both routes that reach it. Written as its own
#  label so the two paths cannot drift apart when one of them gets edited.
# -----------------------------------------------------------------------------

label ida_last_letter:

    ida "Cal knew the mouth better than any man alive. He'd been through worse in that boat and got home."

    ida "The four on the charter didn't know it at all. They'd have been on the rocks inside ten minutes and they were."

    ida "So it wasn't a choice between him and them. It was a choice between the boat that had a chance without me and the boat that had none."

    ida "I sent it where it could do something. That is all I did. Any harbourmaster in the country would have done the same and most of them would have said so afterwards."

    ida "I never said it. Not once, not to his brother, not to my son, not at the inquest."

    ida "Because if I'd said it out loud — that I'd done the correct thing — then I'd have had to also be a woman who could do the correct thing while her husband drowned four hundred yards off her own wall."

    ida "I could not be that woman and still be his wife. So I let them all think I chose. Choosing is at least human."

    ida "It was not a choice. It was arithmetic. And I have never once been able to say that in a room with people in it."

    "The paper is very light in your hands."

    return


# -----------------------------------------------------------------------------

label yard_again:

    "He's under the hull. A hand comes out and waves you off without any real hostility."

    t "Busy. Come back tomorrow, or don't."

    "You stand in the yard a while. The tarpaulin cracks in the wind."

    $ bond("theo", 1)

    return
