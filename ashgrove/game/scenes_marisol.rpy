# =============================================================================
#  ASHGROVE — THE GULL & ANCHOR  (Marisol)
#
#  Marisol gives you warmth immediately and truth almost never. She is the
#  easiest person in town to get to 5 trust and the hardest to get past it.
#
#  She holds two pieces of the story: `cal` at trust 3, and `she_chose` at
#  trust 6 -- the single hardest thing anybody in Ashgrove will say out loud.
# =============================================================================


label visit_harbour:

    $ spend_slot()

    scene bg harbour
    with Dissolve(0.8)
    show marisol at right
    with dissolve

    if day == 1 and once("harbour_d1"):
        call harbour_day1 from _h1
    elif day == 2 and once("harbour_d2"):
        call harbour_day2 from _h2
    elif day == 3 and once("harbour_d3"):
        call harbour_day3 from _h3
    else:
        call harbour_again from _h4

    hide marisol
    return


# -----------------------------------------------------------------------------

label harbour_day1:

    "The café is one room over the water, six tables, and a window that rattles. It smells like fried bread and diesel."

    "The woman behind the counter looks up, and her whole face changes."

    m "Oh."

    m "Oh, you've got her jaw. That's not fair, that. That's not fair on a Tuesday."

    "She's already moving. Plate, pan, kettle. You haven't said anything yet."

    m "Sit. Sit down, love, you're letting the cold in."

    menu:
        "Sit down and let her feed you.":
            $ bond("marisol", 2)
            "You sit. She puts down eggs, bread, and a mug of tea the colour of a brick, and then she sits opposite you and watches you eat like it's a thing she's been saving up for."
            m "Thirty years I've had that pan. Never once cooked for one of you."
            m "Eat."
            "You eat."
            m "Right. Good. Now I've done that, I can be normal at you."
            "She is not normal at you. She refills the mug twice and asks you nothing at all, which you slowly understand is a kindness."

        "Ask her about Ida straight away.":
            $ bond("marisol", -1)
            $ flags.add("pushed_marisol")
            pc "Did you know my grandmother?"
            "The pan doesn't stop moving. Nothing about her changes except that all the warmth goes somewhere else."
            m "Everyone knew Ida."
            pc "That's not what I asked."
            m "No."
            "She sets the plate down in front of you and it's a good plate of food, made with care, and it lands like a door closing."
            m "Eat that. You've had a long bus."
            "She goes back to the counter and wipes a surface that is already clean, and she does not turn around again for a long time."

        "Tell her who you are first.":
            $ bond("marisol", 3)
            $ flags.add("introduced")
            pc "I'm Ida's grandson. I should have said. I'm sorry, I should have led with that."
            "She stops. Both hands flat on the counter."
            m "I know who you are, love. You walked in with her jaw on."
            m "But thank you for saying it. That was well done of you."
            "She cooks. You eat. Halfway through she says, to the window rather than to you —"
            m "She talked about you. Not often. But she knew what you were studying and she knew you'd moved. Somebody was telling her."
            pc "Who?"
            m "Search me. Not me."
            "That is the first lie she tells you and you don't catch it until much later."

    return


# -----------------------------------------------------------------------------

label harbour_day2:

    "The café is empty. She has the radio on low and she turns it off when you come in, which feels like being expected."

    m "Sit down. You want the eggs again or shall I be adventurous."

    if liking("marisol") >= 3:

        "You sit. She doesn't cook this time. She sits."

        m "Go on then. You've got a face on you like a question."

        pc "Who was Cal?"

        "She looks at the window for a while."

        m "Where did you get that name?"

        pc "It's on things. In the house. Two mugs, one name."

        m "..."

        m "Cal was her husband. Your grandfather, though nobody ever made you call him that, did they."

        $ learn("cal")

        m "He had a boat. Half the town had a boat. His was called the {i}Merren{/i} and it was, I'm being honest with you, not a good boat."

        pc "Had?"

        m "Had."

        "She gets up and puts the pan on after all, even though neither of you wants anything, because her hands need something to do."

        m "November of eighty-seven. That's the year you're looking for, and I'd rather you got the rest of it from the archive than from me, because Wren can give it to you straight and I can't."

        $ bond("marisol", 1)

        m "I'll tell you one thing though and then I want to talk about something else."

        m "Whatever your family told you she did — she didn't do it out of coldness. I was there. I want somebody in her family to know that before I die too."

    else:

        "You sit. She cooks, and talks about the fishing quota, and the new people who bought the chandlery, and the weather coming in Thursday."

        "Every time the conversation drifts anywhere near your grandmother she moves it, gently, the way you'd move a child away from a road."

        pc "Marisol —"

        m "Eggs are going cold."

        "You eat the eggs."

        $ bond("marisol", 1)

        "She isn't punishing you. She's just decided you haven't earned it, and she is a woman who thinks that's a real thing you can earn."

    return


# -----------------------------------------------------------------------------

label harbour_day3:

    "She's waiting for you. No pan on, no radio. Two mugs already poured, and one of them is at the seat opposite hers."

    m "Last day."

    pc "Last day."

    if liking("marisol") >= 6 and knows("cal"):

        m "Right. Ask me. Whatever it is. I've been up since four deciding I'd answer it."

        pc "There was one rescue boat. Two boats went down. Which one did she send it to?"

        "The silence goes on long enough that you can hear the water under the floor."

        m "Not his."

        $ learn("she_chose")

        m "There were four on the charter. Not from here. Weekenders, out of Tarn, they'd no business being out in that and everybody said so afterwards."

        m "And there was Cal, on the {i}Merren{/i}, on his own."

        m "She stood in that harbour office with the radio in her hand for — I want to say a minute. People say she took an hour. It was not an hour. I was stood next to her."

        m "And she said, {i}send it to the four.{/i}"

        "Marisol's hands are flat on the table, and very steady, in the way that costs something."

        m "Then she put the radio down and she went outside and she stood on the wall and she watched, because she thought she ought to have to."

        pc "And my family —"

        m "Your family were told she made a choice. Which she did. Nobody ever told them the rest of it, because she wouldn't let anyone, including me."

        $ bond("marisol", 2)

        m "Thirty years, love. She let them all think she was a cold woman for thirty years, because the truth was worse."

        pc "Worse how?"

        m "You'll have to get that off Theo. That's not mine."

    elif liking("marisol") >= 3:

        m "Go on."

        pc "What did she do? In eighty-seven."

        m "..."

        m "She made a call. It was the right one and it cost her everything and I'm not going to sit here and hand you the details like it's gossip."

        pc "It's not gossip. She's my grandmother."

        m "She was. And you've had three days and thirty years, and I've had all of it."

        "That is not fair and she knows it isn't, and she looks away first."

        m "I'm sorry. That was a rotten thing to say."

        $ bond("marisol", 1)

        m "Come back in the morning before your bus. I might be braver in the morning."

        "There is no morning. Your bus is at eight and the sale closes at nine."

    else:

        m "You've been in and out of here three days and you've never once asked me a question I could answer."

        pc "I've asked you plenty."

        m "You've asked me about {i}her{/i}. That's not a question, that's a warrant."

        "She pushes the second mug across anyway."

        m "Drink that. Get your bus. I'm not being cruel, love, I just haven't got it in me to be the one who tells you."

    return


# -----------------------------------------------------------------------------
#  Come back a second time in one day and there's less here. The move is still
#  spent -- that's the point. Nine moves, and you can waste them.
# -----------------------------------------------------------------------------

label harbour_again:

    "The pan's off and the tea's stewed. She gives you a look that says she's glad to see you and has nothing new to give you today."

    m "You'll wear a groove in that floor."

    $ bond("marisol", 1)

    "You sit for a while and watch the boats not move."

    return
