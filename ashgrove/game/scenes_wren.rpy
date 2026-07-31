# =============================================================================
#  ASHGROVE — THE ARCHIVE  (Wren)
#
#  Wren is the spine of the mystery. She holds three of the six pieces, and she
#  is the only character who gates on *precision* rather than warmth: ask her a
#  vague question and you get a vague answer and you have burned a move.
#
#  She is also the safety net. A player who spends every move here still gets
#  four pieces and a real ending -- they just get it cold, with no one's voice
#  attached to it. Which is its own kind of answer about this town.
# =============================================================================


label visit_library:

    $ spend_slot()

    scene bg library
    with Dissolve(0.8)
    show wren at right
    with dissolve

    if day == 1 and once("lib_d1"):
        call lib_day1 from _w1
    elif day == 2 and once("lib_d2"):
        call lib_day2 from _w2
    elif day == 3 and once("lib_d3"):
        call lib_day3 from _w3
    else:
        call lib_again from _w4

    hide wren
    return


# -----------------------------------------------------------------------------

label lib_day1:

    "The archive is the back half of the library and the library is the front half of the old lifeboat station. There is a woman at a desk doing something exacting to a map with a scalpel."

    w "One moment."

    "It is closer to four minutes. She finishes the cut, sets the blade down, and only then looks up."

    w "Right. You're Ida Rennick's grandson, you got in on the Tuesday bus, and you want something you don't know the name of yet."

    pc "How do you —"

    w "It's a town of six hundred people and I keep the records. Sit."

    "She is somewhere in her forties, entirely unbothered by you, and the most immediately useful person you have met since you arrived."

    menu:
        "\"What can you tell me about my grandmother?\"":
            "She sighs, but it's not unkind. It's the sigh of someone who has heard a bad question and is going to explain why."
            w "Nothing. That's not obstruction, that's the honest answer to the question you asked."
            w "I'm an archive, not an obituary. Ask me for a document and I will put it in your hands in ninety seconds. Ask me what somebody was {i}like{/i} and you want the café."
            pc "Then what document should I ask for?"
            w "Better. Much better."
            $ bond("wren", 2)
            w "Try: what official positions did Ida Rennick hold in this town."
            pc "...What official positions did Ida Rennick hold in this town?"
            w "One."
            "She is already at the shelf. She was at the shelf before you finished the sentence."
            w "Harbourmaster. Appointed 1979, and she still had it in 1987, which is the year you're actually here about even if nobody's told you that yet."
            $ learn("harbourmaster")

        "\"What official positions did Ida Rennick hold here?\"":
            $ bond("wren", 3)
            $ flags.add("asked_wren_well")
            "Something happens to her face that is almost certainly approval."
            w "Oh, that's a good question. Nobody asks me good questions."
            "She's at the shelf before you've finished. The ledger comes down and opens flat at a page she did not have to look for."
            w "One position. Harbourmaster. Appointed 1979."
            w "She still held it in 1987."
            $ learn("harbourmaster")
            w "I've put an emphasis on that year and I'd like you to notice that I did."

        "\"I don't really know what I'm looking for.\"":
            $ bond("wren", 1)
            w "No. Most people don't. That's fine."
            "She puts the scalpel away and folds her hands."
            w "Here is how this works. I hold the harbour records, the parish register, the lifeboat log and forty years of the {i}Ashgrove Herald{/i}, which is a rag and I keep it under protest."
            w "Come back when you have a name, a year, or a document. Any one of the three and I can work."
            w "Until then you're better off down the harbour where they deal in the other kind of information."
            pc "Which is?"
            w "Unreliable. But warmer."

    w "Come back tomorrow. Bring me the year."

    return


# -----------------------------------------------------------------------------

label lib_day2:

    "She has something on the desk under a cloth before you're through the door, which means she has been expecting you and has been enjoying it."

    if knows("harbourmaster"):

        pc "The harbourmaster's log. November 1987."

        w "Yes."

        "She lifts the cloth. It's a hardbacked ledger, salt-stained down one edge, and it is already open."

        w "Fourteenth of November. Force ten, gusting eleven, out of the north-east. Worst sea this coast recorded in the eighties."

        w "Two vessels lost outside the mouth inside forty minutes. The {i}Merren{/i}, single-handed, local. And a chartered ketch out of Tarn with four aboard."

        $ learn("the_storm")

        "The entries are in your grandmother's handwriting. It gets worse down the page, and then at 21:40 it stops being handwriting at all and becomes something you can barely read."

        w "She wrote that log while it was happening. Harbourmasters are required to. Most of them fill it in afterwards over a drink."

        w "She didn't."

        $ bond("wren", 2)

        if not knows("cal"):
            pc "The {i}Merren{/i} — whose boat was that?"
            w "Callum Rennick. Her husband."
            "She says it the way she says everything, which is the only reason you can hear it at all."
            $ learn("cal")
            w "I'm aware that's a difficult sentence. I've found that people prefer difficult sentences delivered plainly, and I'm not able to deliver them any other way."

        w "There is a further document. I'm not going to fetch it today."

        pc "Why not?"

        w "Because you'd read it as a fact and it isn't one, it's a decision, and I want you to have heard a human being say it out loud first."

        w "Go to the café."

    else:

        pc "I want to know what happened to my grandmother."

        w "Still not a document."

        "She waits. You don't have anything better."

        w "All right. I'll give you one for free, because you've come twice and that's twice more than your father ever did."

        w "Your grandmother was harbourmaster of this town. That is a job with legal duties, and the year that matters is 1987."

        $ learn("harbourmaster")
        $ bond("wren", 1)

        w "Now go away and come back with a proper request. I mean that pleasantly."

    return


# -----------------------------------------------------------------------------

label lib_day3:

    "The ledger is still out. So is a second, thinner folder that wasn't there yesterday."

    if liking("wren") >= 4 and knows("the_storm"):

        w "You came back. Good. Sit down, this is the one that matters."

        "She opens the folder. It's a single sheet — a maintenance and readiness record, ruled in columns, deeply boring, and it stops your breath."

        w "Ashgrove had one rescue launch. The {i}Bellwether{/i}. Six metres, twin outboard, crewed by whoever was on the wall when the horn went."

        w "In a force ten she could make one run outside the mouth. One. That is not my opinion, that's the coxswain's statement at the inquest, and he was a cautious man who thought {i}one{/i} was optimistic."

        $ learn("one_boat")

        "You look at the sheet for a while."

        pc "Two boats went down."

        w "Two boats went down."

        pc "And one launch that could go out once."

        w "Yes."

        $ bond("wren", 2)

        w "I have sat with that document for eleven years and I want to say something that isn't archival, which I don't do."

        pc "Go on."

        w "Every single person in this town has an opinion about what she chose. Not one of them has read this sheet."

        w "They think she was given a terrible choice. She wasn't. She was given a sum, and she did it correctly, in ninety seconds, in the dark."

        w "That's much worse. Nobody wants it to be that."

    elif knows("the_storm"):

        w "You want the launch records."

        pc "I do."

        w "I can see that you do."

        "She doesn't move to get them."

        w "You've been in here three times and you've treated this room like a vending machine. That's not a moral complaint, I've had worse, but I'm not a vending machine and this last one isn't a free document."

        pc "What do you want?"

        w "Nothing you can give me by Friday. That's rather the problem."

        $ bond("wren", 1)

        w "Go and talk to somebody who loved her. You've got until the tide."

    else:

        w "You've left it very late and you've come at it from the wrong end."

        w "You want a story and you've never once asked me for a date."

        "She closes the ledger, not unkindly."

        w "Whatever you sign tomorrow, sign it knowing you had three days and a town full of people who were waiting to be asked."

    return


# -----------------------------------------------------------------------------

label lib_again:

    "She looks up, registers that you have nothing new to ask, and looks back down at the map."

    w "I'm still here. The documents are still here. Come back with a question."

    $ bond("wren", 1)

    return
