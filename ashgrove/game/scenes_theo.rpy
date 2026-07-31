# =============================================================================
#  ASHGROVE — THE BOATYARD  (Theo)
#
#  Theo is the inverse of Marisol: hostile early, and the only person who will
#  give you the last piece of the story. He starts at 0 and he starts angry,
#  and getting him to 7 takes deliberate choices on all three days.
#
#  He holds `her_words` -- Ida's own explanation, which she gave to him and
#  not to her son. Most first playthroughs will not get it. That's deliberate.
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

    if liking("theo") >= 2:

        t "Sit down or don't."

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

        if knows("cal"):
            pc "Can I ask you about Cal?"
            t "..."
            t "You can ask. I'll not answer today."
            t "She left me something about all that. Told me not to open it. I haven't."
            t "And before you say it — no, you can't have it. Not because you're you. Because I've had it a year and I've not earned opening it myself yet."
            $ bond("theo", 1)
            $ flags.add("knows_about_envelope")

    else:

        t "Still here."

        pc "Still here."

        t "Thought you'd have signed and gone."

        "He drinks his tea and watches the water and does not offer you anything else, and after a few minutes standing there you realise you are the only one finding the silence difficult."

        $ bond("theo", 1)

        t "Tide's in at four if you want to see the mouth properly. That's where it happened, if nobody's told you."

        pc "Where what happened?"

        t "Ask Wren."

    return


# -----------------------------------------------------------------------------

label yard_day3:

    "He's not working. That's the first thing you notice. He's sat on the blocks under the {i}Merren{/i} with an envelope in his hands, and it is a very old envelope."

    t "I opened it last night."

    pc "..."

    if liking("theo") >= 7 and knows("she_chose"):

        t "She wrote it about a month before. Handwriting's gone all over the place."

        "He turns it over a few times. Doesn't open it again — he doesn't need to."

        t "You know what she did. With the launch."

        pc "I know."

        t "Then you know what everyone got told. Cold woman, made a hard call, four strangers over her own husband."

        t "That's not what it says."

        "He hands it to you. You have to take it carefully because the fold has almost worn through."

        $ learn("her_words")

        ida "Cal knew the mouth better than any man alive. He'd been through worse in that boat and got home."

        ida "The four on the charter didn't know it at all. They'd have been on the rocks inside ten minutes and they were."

        ida "So it wasn't a choice between him and them. It was a choice between the boat that had a chance without me and the boat that had none."

        ida "I sent it where it could do something. That is all I did. Any harbourmaster in the country would have done the same and most of them would have said so afterwards."

        ida "I never said it. Not once, not to his brother, not to my son, not at the inquest."

        ida "Because if I'd said it out loud — that I'd done the correct thing — then I'd have had to also be a woman who could do the correct thing while her husband drowned four hundred yards off her own wall."

        ida "I could not be that woman and still be his wife. So I let them all think I chose. Choosing is at least human."

        ida "It was not a choice. It was arithmetic. And I have never once been able to say that in a room with people in it."

        "The paper is very light in your hands."

        t "Aye."

        "Neither of you says anything for a while. The tide comes up the slip."

        $ bond("theo", 2)

        t "Thirty years, and the thing she couldn't live with wasn't that she got it wrong."

        t "It's that she got it right."

    elif liking("theo") >= 4:

        t "It's about your grandad. And the launch. And what she did."

        pc "Can I read it?"

        "He looks at you for a long moment, and you can see him genuinely weighing it, and you can see him decide against."

        t "No."

        t "Not — look. It's not spite. You've been all right, these three days. Better than I expected off you."

        t "But she gave it to me. And you're going to be on a bus in the morning and I'm going to still be here, and I've got to live in a town where I gave away the only thing she left me to a lad who was passing through."

        $ bond("theo", 1)

        t "I'm sorry. I know that's a rotten answer."

        "It is. It's also completely fair, and you can't find anything to say against it."

    else:

        "He sees you and puts the envelope inside his jacket in one movement, like you might take it."

        t "No."

        pc "I haven't asked you anything."

        t "You've been here three days and you've asked me about her twice and about me never once. So — no."

        t "Sign your papers. Get your bus."

        "He goes back under the hull and this time you know he isn't coming out."

    return


# -----------------------------------------------------------------------------

label yard_again:

    "He's under the hull. A hand comes out and waves you off without any real hostility."

    t "Busy. Come back tomorrow, or don't."

    "You stand in the yard a while. The tarpaulin cracks in the wind."

    $ bond("theo", 1)

    return
