# =============================================================================
#  ASHGROVE — IDA'S LETTERS
#
#  One arrives each morning. She wrote all three before she died and paid the
#  post office to send them on a schedule, which is exactly the kind of thing
#  she would do.
#
#  Mechanically these are the tutorial: each letter points the player at the
#  person worth spending a move on that day. They can ignore it. Some should.
# =============================================================================


label letter_day_1:

    scene bg house
    with Dissolve(1.0)

    "The envelope is thick, cheap paper. Your name on the front and nothing else."

    ida "So you came. I owed you fifty pence on that, and I've left it in the jar by the door."

    ida "You'll want to be gone by Friday. That's sensible and I won't argue with it."

    ida "But before you go and before you ask anybody anything, walk down to the harbour and let Marisol feed you. She will try. Let her."

    ida "She has been waiting thirty years to feed somebody from my family and it would cost you very little."

    ida "Don't ask her about me on the first day. She'll lie, and then she'll feel wretched about it, and that helps nobody."

    ida "— I."

    "There's no signature. Just the one letter, pressed hard enough to score the paper."

    return


label letter_day_2:

    scene bg house
    with Dissolve(1.0)

    "The second letter is thinner. She was running out of things she was willing to say."

    ida "By now somebody has told you I was difficult. That's true, and it isn't the interesting part."

    ida "Go to the archive and ask Wren for the harbourmaster's log. November 1987."

    ida "Not the newspaper. The newspaper got it wrong on purpose, to be kind to me, and I have never forgiven it for that."

    ida "Ask for the log. She'll know the one."

    ida "— I."

    return


label letter_day_3:

    scene bg house
    with Dissolve(1.0)

    "The last envelope is the smallest. Four lines."

    ida "This is the end of what I can tell you on paper."

    ida "Theo has the rest. I gave it to him a year ago and told him not to open it, which was unfair of me, and he didn't, which tells you everything about him."

    ida "He won't hand it over because you're family. He'll hand it over because you earned it. Those are different and he knows the difference better than your father ever did."

    ida "I'm sorry I never said any of this to your face. I had thirty years and I used all of them badly."

    ida "— Ida."

    "She signed this one."

    return
