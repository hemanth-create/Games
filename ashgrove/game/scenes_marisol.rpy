# =============================================================================
#  ASHGROVE — THE GULL & ANCHOR  (Marisol)
#
#  Marisol gives you warmth immediately and truth almost never. She is the
#  easiest person in town to get to 5 trust and the hardest to get past it.
#
#  She cannot be talked round, but she cannot argue with paper. Bring her
#  something Wren dug out of the archive and she stops being able to deflect --
#  that is her whole design. Warmth alone gets you most of the way; the last
#  step needs a document you had to spend another move to find.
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
#  Day 2. Four ways to spend the move, and they are genuinely different trades:
#  a document if you went to Wren first, a fact if you're willing to spend
#  trust for it, trust if you're willing to go home with nothing.
# -----------------------------------------------------------------------------

label harbour_day2:

    "The café is empty. She has the radio on low and she turns it off when you come in, which feels like being expected."

    m "Sit down. You want the eggs again or shall I be adventurous."

    menu:

        "Tell her Wren showed you the harbourmaster's log." if knows("harbourmaster"):

            $ tell("marisol", "harbourmaster")

            pc "Wren pulled the harbour records for me. Ida was harbourmaster. Nineteen seventy-nine right through."

            "She goes very still, in the way people do when a thing they have been steering around all week finally gets said in their own café."

            m "Did she."

            pc "You knew that."

            m "Course I knew that. Everyone knew that. It's not a secret, love, it's a job."

            pc "Then why has nobody said it?"

            m "..."

            "She sits down. That's new. She has not once sat down while you were eating."

            m "Because if I say she was harbourmaster then the next thing you ask is what a harbourmaster {i}does{/i}, and then we're in it, aren't we."

            $ bond("marisol", 1)

            m "All right. Ask me a thing about the house instead and I'll answer it properly. Two mugs on that drainer, is it? You've noticed the two mugs."

            pc "I've noticed the two mugs."

            m "Cal. His name was Cal, he was her husband, and he had a boat called the {i}Merren{/i} that was, I'm being honest with you, not a good boat."

            $ learn("cal")

            m "That's your lot for today and I've gone further than I meant to."

            m "Go and see Wren again. Ask her for November of eighty-seven. She can give you that straight and I can't."

        "Ask about the two mugs on the drainer.":

            "You sit. She doesn't cook this time. She sits."

            m "Go on then. You've got a face on you like a question."

            pc "There are two mugs on the drainer at the house. Only one's ever been used."

            if liking("marisol") >= 3:

                "She looks at the window for a while."

                m "Cal. Her husband. Your grandfather, though nobody ever made you call him that, did they."

                $ learn("cal")

                m "He had a boat. Half the town had a boat. His was the {i}Merren{/i} and it was not a good boat."

                pc "Had?"

                m "Had."

                "She gets up and puts the pan on after all, even though neither of you wants anything, because her hands need something to do."

                $ bond("marisol", 1)

                m "November of eighty-seven is the year you're after. Get the rest from the archive. Wren can say it straight out and I have never once managed to."

            else:

                m "Two mugs is two mugs. People keep things."

                "And that's the end of that. She cooks, and talks about the fishing quota, and the new people who bought the chandlery, and the weather coming in Thursday."

                "Every time the conversation drifts anywhere near your grandmother she moves it, gently, the way you'd move a child away from a road."

                $ bond("marisol", 1)

                "She isn't punishing you. She's decided you haven't earned it, and she is a woman who thinks that's a real thing a person can earn."

        "Push her. Ask what this town says she did.":

            pc "What do people here say she did?"

            "The radio is off and the pan is off and there is nothing for her to do with her hands."

            m "Don't."

            pc "Somebody has to tell me. I've got three days."

            m "{i}Don't{/i}, love."

            "She says it hard enough that the window rattles, or the wind does, and neither of you is sure which."

            m "There was a storm. Her husband was in it. That's what this town says she did and I'll not put another word on it in my own café."

            $ learn("cal")
            $ bond("marisol", -2)
            $ flags.add("pushed_marisol_hard")

            "You have what you came for. It cost more than it was worth and you both know it."

            m "Your eggs are going cold."

            "You eat them. She stands at the counter with her back to you until you leave."

        "Don't ask her anything. Let her talk about the quota.":

            "You let her cook. You let her talk."

            "She tells you about the quota, and the chandlery, and a man called Bern who has been wrong about the weather every day for forty years and has never once let it discourage him."

            "You do not learn a single thing about your grandmother."

            $ bond("marisol", 3)

            "At the door she catches your sleeve, which she has not done before."

            m "You're the first one of them that's just sat and let me talk."

            m "Come back tomorrow. I'll have found some nerve by then, maybe."

    return


# -----------------------------------------------------------------------------
#  Day 3. The last piece she has is `she_chose`, and there are three roads to
#  it: a document from Wren, thirty years of warmth, or news from Theo. Push
#  her too hard on day 2 and the warm road is shut.
# -----------------------------------------------------------------------------

label harbour_day3:

    "She's waiting for you. No pan on, no radio. Two mugs already poured, and one of them is at the seat opposite hers."

    m "Last day."

    pc "Last day."

    menu:

        "Ask her which boat the launch went to." if knows("one_boat"):

            $ tell("marisol", "one_boat")

            pc "Wren showed me the readiness sheet for the {i}Bellwether{/i}. One run. That's all it had in that sea."

            pc "Two boats went down and the launch could only go to one of them."

            "Marisol closes her eyes."

            m "She kept that sheet, you know. Ida. Photocopy of it, in the desk. I always thought that was the cruellest thing she owned."

            pc "Which boat did she send it to?"

            "The silence goes on long enough that you can hear the water moving under the floor."

            m "Not his."

            $ learn("she_chose")

            m "There were four on the charter. Weekenders, out of Tarn, no business being out in that and everybody said so afterwards."

            m "And there was Cal, on the {i}Merren{/i}, on his own."

            m "She stood in that harbour office with the radio in her hand for — I want to say a minute. People say she took an hour. It was not an hour, I was stood next to her."

            m "And she said, {i}send it to the four.{/i}"

            "Marisol's hands are flat on the table, and very steady, in the way that costs something."

            m "Then she put the radio down and she went out and stood on the wall and watched, because she thought she ought to have to."

            $ bond("marisol", 2)

            m "You'd not have got that out of me on Tuesday. But you brought me a piece of paper with numbers on it, and I've never in my life been able to argue with those."

            m "The rest isn't mine. Theo's got the rest."

        "Ask her gently what happened." if liking("marisol") >= 6 and "pushed_marisol_hard" not in flags:

            pc "You don't have to tell me. I'd like you to, but you don't have to."

            "That, of all the things you have said in three days, is the one that works."

            m "..."

            m "Oh, that's not fair. That's exactly how she used to do it."

            "She pours herself the second mug after all."

            m "Not his. She sent the launch to the other boat."

            $ learn("she_chose")

            m "Four of them on a charter out of Tarn, nobody from here, no business being out in that weather. And Cal on his own on the {i}Merren{/i}."

            m "I was stood next to her when she said it. {i}Send it to the four.{/i}"

            m "And then she went and stood on the wall and watched, because she thought she ought to have to."

            $ bond("marisol", 2)

            m "Thirty years I've had that in me. Thank you for asking me nicely. Your father never did."

            m "The rest of it's Theo's. She left him something and I've never asked what."

        "Tell her Theo opened the envelope." if knows("her_words"):

            $ tell("marisol", "her_words")

            pc "Theo opened it. The thing she left him."

            m "Did he."

            pc "It says she didn't choose. It says it was arithmetic. Cal knew the mouth, the four didn't, so the launch went where it could actually do something."

            "Marisol puts both hands over her face, and stays like that long enough that you start to worry."

            m "That woman."

            m "That absolute — thirty years. Thirty years she let this town think she'd picked."

            $ learn("she_chose")
            $ bond("marisol", 3)

            m "I asked her once. Nineteen ninety-something, we'd both had a drink. I said Ida, why did you send it to the four."

            m "And she looked at me and she said, {i}because I'm a harbourmaster, Mari.{/i}"

            m "And I thought that was her being cold. I have thought that for thirty years."

            "She takes her hands away. Her face is wrecked and entirely calm."

            m "It wasn't cold. She was telling me the whole answer and I wasn't listening."

        "Don't ask. Just sit with her.":

            "You sit. She pours. Neither of you says anything for a long time and it is not uncomfortable."

            m "You're not going to ask, are you."

            pc "No."

            m "..."

            m "Your grandmother would have asked. She'd have asked on Tuesday and she'd have been rude about it."

            $ bond("marisol", 3)

            m "I'm glad you didn't. I don't know what that says about me."

            "The tide comes up. Somewhere out past the mouth a bell is ringing on a marker buoy, the way it has every day of her life and every day of Ida's."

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
