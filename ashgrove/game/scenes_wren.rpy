# =============================================================================
#  ASHGROVE — THE ARCHIVE  (Wren)
#
#  Wren is the spine of the mystery. She holds three of the six pieces, and she
#  gates on *precision* rather than warmth: ask a vague question, get a vague
#  answer, and you have burned a move.
#
#  She is also the safety net. A player who alienates everyone else can still
#  reach four pieces and a real ending here -- they just get it cold, with no
#  one's voice attached to it, which is its own answer about this town.
#
#  And she trades. Bring her something a person said out loud and she will give
#  you back the document that proves it, whether or not she likes you yet.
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
#  Day 2. A name works as well as a year here -- if the café gave you `cal`,
#  you can walk in with that instead and get to the same place by a different
#  road. Bring her nothing and she still won't let you leave empty-handed.
# -----------------------------------------------------------------------------

label lib_day2:

    "She has something on the desk under a cloth before you're through the door, which means she has been expecting you and has been enjoying it."

    menu:

        "Ask for the harbourmaster's log, November 1987." if knows("harbourmaster"):

            $ tell("wren", "harbourmaster")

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
                w "I'm aware that is a difficult sentence. I've found people prefer difficult sentences delivered plainly, and I am not able to deliver them any other way."

            w "There is a further document. I'm not fetching it today."

            pc "Why not?"

            w "Because you would read it as a fact, and it isn't one, it's a decision. I want you to have heard a human being say it out loud first."

            w "Go to the café."

        "Ask her about Callum Rennick." if knows("cal"):

            $ tell("wren", "cal")

            pc "Callum Rennick. I want whatever you've got."

            "She stops with her hand halfway to the cloth."

            w "Somebody's been talking to you properly. Good."

            w "Callum Rennick, born 1948, married Ida Vasey 1971. One boat, the {i}Merren{/i}, registered here. Died 14 November 1987."

            "She lifts the cloth. The ledger underneath is open at a page she did not need to look for."

            w "Which is the same night as this. Harbourmaster's log, force ten out of the north-east. Two boats lost outside the mouth inside forty minutes."

            w "The {i}Merren{/i}, single-handed. And a chartered ketch out of Tarn with four aboard."

            $ learn("the_storm")

            if not knows("harbourmaster"):
                pc "Who was harbourmaster?"
                w "Your grandmother. Appointed 1979, still in post that night."
                $ learn("harbourmaster")
                w "I can see that landing. Take a moment."

            "The entries are in Ida's handwriting, and at 21:40 it stops being handwriting and becomes something you can barely read."

            $ bond("wren", 2)

            w "She wrote that while it was happening. She was required to. Most of them fill it in afterwards over a drink."

            w "There is one more document and you are not having it today. Go and let somebody say it out loud to you first."

        "Ask her what she thinks happened.":

            w "No."

            pc "That's it? No?"

            w "I have opinions. I keep them in a different building."

            "She does, however, put the kettle on, which from her is practically an embrace."

            w "I will say this much, because it's procedure and not opinion."

            w "A harbourmaster in 1987 had statutory duties. When a vessel went down, the decisions were hers and the record was hers, and both of those things were legally her name on a page."

            $ bond("wren", 1)

            w "Whatever this town thinks it knows about your grandmother, it is thinking about a woman doing a job. Come back with a year and I'll show you the job."

        "Tell her you still don't know what to ask for.":

            w "Still not a document."

            "She waits. You don't have anything better."

            w "All right. One for free, because you've come twice, and that is twice more than your father ever did."

            w "Your grandmother was harbourmaster of this town. That is a post with legal duties. The year that matters is 1987."

            $ learn("harbourmaster")
            $ bond("wren", 1)

            w "Now go away and come back with a proper request. I mean that pleasantly."

    return


# -----------------------------------------------------------------------------
#  Day 3. The readiness sheet is the piece that reframes everything, and Wren
#  will trade it for something she can't get herself: what a person said out
#  loud. Bring her Marisol's account and rank stops mattering.
# -----------------------------------------------------------------------------

label lib_day3:

    "The ledger is still out. So is a second, thinner folder that wasn't there yesterday."

    menu:

        "Tell her what Marisol said about the four." if knows("she_chose"):

            $ tell("wren", "she_chose")

            pc "Marisol was standing next to her. She says Ida sent the launch to the charter. To the four."

            "Wren sits back. For the first time in three days she looks like somebody who has been handed something instead of asked for something."

            w "She's never said that to me. Eleven years I've had this folder and she has never once said that to me."

            pc "Would you have asked her?"

            w "No. Obviously not. That's rather the trouble with me."

            "She opens the folder without being asked. A single sheet, ruled in columns, deeply boring."

            w "Then you should have this, and you should have it today."

            w "Ashgrove had one rescue launch. The {i}Bellwether{/i}. Six metres, twin outboard, crewed by whoever was on the wall when the horn went."

            w "In a force ten she could make one run outside the mouth. One. That's the coxswain's statement at the inquest, and he was a cautious man who thought {i}one{/i} was optimistic."

            $ learn("one_boat")
            $ bond("wren", 3)

            "You look at the sheet for a while."

            pc "So it was never two boats and a choice."

            w "It was two boats and one run."

            w "Every person in this town has an opinion about what she chose. Not one of them has read this sheet."

            w "They think she was given a terrible choice. She wasn't. She was given a sum, and she did it correctly, in ninety seconds, in the dark."

            w "That is very much worse, and nobody wants it to be that."

        "Ask for the launch readiness records." if knows("the_storm") and liking("wren") >= 4:

            w "You came back. Good. Sit down, this is the one that matters."

            "She opens the folder. A single sheet — a maintenance and readiness record, ruled in columns, deeply boring, and it stops your breath."

            w "Ashgrove had one rescue launch. The {i}Bellwether{/i}. Six metres, twin outboard, crewed by whoever was on the wall when the horn went."

            w "In a force ten she could make one run outside the mouth. One. That is not my opinion, that's the coxswain's statement at the inquest, and he was a cautious man who thought {i}one{/i} was optimistic."

            $ learn("one_boat")

            "You look at the sheet for a while."

            pc "Two boats went down."

            w "Two boats went down."

            pc "And one launch that could go out once."

            w "Yes."

            $ bond("wren", 2)

            w "I have sat with that document for eleven years and I am about to say something that isn't archival, which I don't do."

            pc "Go on."

            w "Every single person in this town has an opinion about what she chose. Not one of them has read this sheet."

            w "They think she was given a terrible choice. She wasn't. She was given a sum, and she did it correctly, in ninety seconds, in the dark."

            w "That's much worse. Nobody wants it to be that."

        "Ask about the inquest.":

            w "January 1988. Four days, in the Tarn magistrates' court because ours flooded."

            "She finds it without looking. Of course she does."

            w "Finding: no fault. The harbourmaster acted within her duties and the conditions were beyond the launch's rated capacity."

            pc "No fault."

            w "No fault. In law that is the strongest thing anybody can say about a person, and it is worth precisely nothing at a family Christmas."

            $ bond("wren", 2)

            w "Your grandmother gave evidence for one hour and forty minutes. It is all here, and there is not one sentence in it about herself."

            w "She was asked directly why she gave the order she gave. She said, and I am quoting, {i}it was the correct order.{/i}"

            w "Then she sat down. That is the entire defence she ever offered, in her whole life, to anybody."

        "Ask her why she cares this much.":

            "It's not the question she was braced for."

            w "..."

            w "I moved here in 2014 for a job that pays badly, in a building that floods, cataloguing a town that has never once come in to read its own records."

            w "Nobody visits an archive. They visit a café."

            pc "That wasn't what I asked."

            w "No, it wasn't. You're getting better at this."

            $ bond("wren", 3)

            w "Because she came in. Every November, for eleven years, your grandmother came in and sat where you're sitting and read the same log."

            w "Never asked me for anything. Never explained. Put it back on the right shelf, which almost nobody does."

            w "She was the only person in this town who thought what I keep here was worth anything. So yes. I care a great deal, and I would rather you had not made me say so."

    return


# -----------------------------------------------------------------------------

label lib_again:

    "She looks up, registers that you have nothing new to ask, and looks back down at the map."

    w "I'm still here. The documents are still here. Come back with a question."

    $ bond("wren", 1)

    return
