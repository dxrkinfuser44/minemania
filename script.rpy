label start:
    window auto
    if persistent.prestige_cycles > 0:
        jump ng_plus_intro
    else:
        jump act1_intro

label ng_plus_intro:
    scene bg black
    with fade

    "You open your eyes and the ceiling is the same ceiling."
    "The water stain in the corner looks like a question mark. You noticed that last time."
    "Or the time before that."
    "Your hands know the weight of the briefcase before you pick it up. Your feet know the number of steps to the door."

    "There is a memo on the desk."
    "It is addressed to you, which would be unremarkable, except that it was filed [persistent.prestige_cycles] cycle(s) ago."
    "The date is wrong in a way that suggests it was never right."

    "You read it anyway. You always read it."

    show vale
    with dissolve

    vale "Welcome to Site 7! Or — welcome back, I should say. We kept your parking space."
    vale "The previous manager left everything in excellent order. Well. They left everything."
    vale "I'm sure you'll find the transition seamless. Most people don't even notice."

    "That last sentence sits in the air a moment too long."
    "You notice."

    hide vale
    with dissolve

    jump act1_intro

label act1_intro:
    scene bg hallow_creek
    with fade

    "Hallow Creek, West Virginia."
    "Population: recovering. Industry: singular. Horizon: optimistic, according to the brochure."
    "The brochure was printed by DeepCore Mineral Holdings. It is laminated."
    "You are the new Site Manager for Excavation Site 7."
    "This is either an opportunity or a punishment. The paperwork does not clarify."

    show vale smiling at right
    with dissolve

    vale "There you are! Right on schedule."
    vale "I'm Director Vale. Corporate liaison, oversight coordinator, and — between us — the one who keeps the lights on around here."
    vale "Site 7 has been operational for just under two years. Modest output, excellent safety record, tremendous upside."
    vale "The previous manager left rather suddenly. Personal reasons. Nothing to do with the site."
    vale "Your role is simple: keep the mine productive, keep the town happy, and keep the reports flowing upstream."
    vale "DeepCore believes in its people. That's not just a slogan — it's printed on the mugs."
    vale "So! How are you feeling about all this?"

    menu:
        "I'm excited to be here! This is a real opportunity.":
            $ adjust_relation("vale", 5)
            vale "That's the spirit! I knew HR made the right call."
            vale "Enthusiasm is the single greatest predictor of success. I read that in a report I wrote."
            "Vale's smile does not waver. You are not sure it has settings."

        "I'm here to do the job professionally and efficiently.":
            $ adjust_relation("vale", 2)
            $ adjust_relation("mira", 2)
            vale "Practical. I appreciate that."
            vale "The last manager was also practical. Very organized desk. Left it spotless, in fact."
            "There is something rehearsed about the way he says this."

        "...Why did the last manager really leave?":
            $ adjust_relation("vale", -5)
            $ adjust_relation("ronan", 5)
            vale "As I said — personal reasons."
            vale "Some people simply aren't suited to the unique demands of resource extraction."
            vale "I'm confident you're made of sterner stuff."
            "His tone does not change. The warmth is structural, not emotional."

    hide vale smiling
    with dissolve

    show mira at left
    with dissolve

    mira "Oh good, you're here. I was starting to think they'd sent another temp."
    mira "Mira Vasquez, chief engineer. I handle everything below ground level, which turns out to be most things."
    mira "Site 7 is straightforward — vertical shaft mine, three working levels, standard mineral extraction."
    mira "We had some geological surveys come back interesting last quarter, but interesting isn't the same as profitable, so."
    mira "The crew is solid. Equipment is... adequate. The ventilation system has opinions, but it works."
    mira "I've been here since the beginning. Watched the town come back to life around this mine."
    mira "People have jobs again. The diner reopened. Kids are back in the school."
    mira "It matters, is what I'm saying. The work here matters."
    mira "So — any questions for me?"

    menu:
        "What's the safety record like? Any incidents I should know about?":
            $ adjust_relation("mira", 5)
            mira "Smart question. I like that you asked it first."
            mira "We've had minor incidents — equipment wear, a small collapse on Level 2 that we shored up. Nothing catastrophic."
            mira "I run the safety protocols myself. Personally. Every week."
            mira "The previous manager was less... attentive to that side of things."
            mira "But you're asking, which already puts you ahead."
            "She smiles, and the smile is genuine, and it is also tired."

        "What are the profit projections looking like?":
            $ adjust_relation("vale", 3)
            $ adjust_relation("mira", -3)
            mira "Right to business, huh."
            mira "Profits are steady. Nothing spectacular. DeepCore wants more, but DeepCore always wants more."
            mira "Just... remember there are people at the bottom of those spreadsheets."
            "Her expression doesn't change, exactly. But something behind it does."

    hide mira
    with dissolve

    show ronan at center
    with dissolve

    ronan "Ronan Tully."
    ronan "Third generation miner. My grandfather worked these hills. My father after him."
    ronan "I run the deep crew."

    "He does not elaborate. He seems to consider three sentences a generous introduction."

    ronan "You're the new manager."
    ronan "Seventh one."
    "He says this with no particular emphasis. It is a fact, like weather."

    menu:
        "Seven managers? What happened to the others?":
            $ adjust_relation("ronan", 5)
            if "ronan_hint_multiple_owners" not in persistent.known_history:
                $ persistent.known_history.append("ronan_hint_multiple_owners")
            ronan "They left."
            ronan "Different reasons. Same result."
            ronan "My grandfather kept a journal. Every entry from his years in the mines."
            ronan "He wrote about the sounds first. 1962."
            ronan "Company was called Appalachian Mineral then. Different name. Same hole."
            ronan "He thought the mountain was settling. Natural process."
            ronan "Took him four years to stop believing that."
            "Ronan looks at you with eyes that have spent too many hours underground."
            ronan "You seem alright. Don't make me wrong about that."

        "Tell me about current operations. What should I expect?":
            $ adjust_relation("ronan", 3)
            ronan "Three active levels. Crew of forty-two."
            ronan "We pull manganese mostly. Some copper. Trace minerals DeepCore gets excited about."
            ronan "The rock is stable down to about 600 meters. Below that, it gets... different."
            ronan "You'll see."
            "He nods once, which appears to be his version of a warm farewell."

    hide ronan
    with dissolve

    "You have met your team."
    "The sun is setting over Hallow Creek and the mountains are turning the color of old copper."
    "Somewhere below your feet, the mine waits."
    "It has been waiting for a long time."

    jump act1_first_day

label act1_first_day:
    $ grant_credits_idle(120)

    call screen mine_dashboard

    scene bg diner
    with fade

    "The Hallow Creek Diner serves coffee that tastes like it was brewed during the previous administration."
    "This is not a complaint. It has character. The character is bitterness."
    "The booths are red vinyl patched with duct tape. The jukebox plays three songs, all by the same artist, who may not exist."
    "Two miners sit in the corner booth arguing about football with the quiet intensity of people who have nothing else to argue about."
    "The post office next door opened last spring. Before the mine, the nearest one was forty minutes away."
    "There's a fountain in the town square. It doesn't work yet, but someone put flowers in it."
    "Hallow Creek is a town in the process of remembering how to be a town."
    "You are, apparently, part of that process."

    call screen memo_reader("Director Vale", "Q1 Projections — Excavation Site 7", ["Dear Site Manager,", "", "Welcome aboard! As discussed in my previous six memos (see attachments A through F, which you will not find attached, as our email system considers attachments 'optional content'), Site 7 is entering an exciting new phase of operational growth.", "", "Q1 projections indicate a 12%% increase in mineral yield, which I am told is 'within acceptable parameters.' I have never been told what the unacceptable parameters are. I choose to find this encouraging.", "", "Please review the onboarding materials at your earliest convenience. Your earliest convenience was, according to HR, last Tuesday.", "", "A reminder that all Site Managers are required to file weekly reports using Form 7-B (Revised) (Revised Again) (Final) (Final v2).", "", "Looking forward to a productive quarter!", "", "Warm regards,", "Director Vale", "Corporate Liaison, DeepCore Mineral Holdings", "", "P.S. The coffee machine on Level 2 is not broken. It is 'undergoing a performance review.'"])

    "You have not received any previous memos."
    "This is the first one."
    "It references six others."
    "You check your inbox twice to be sure."

    jump act1_sounds

label act1_sounds:
    $ flag_sounds_reported = True
    $ current_depth = 700

    scene bg deep_mine
    with fade

    show ronan serious at center
    with dissolve

    ronan "Manager."
    ronan "We need to talk."
    ronan "The deep crew has been reporting sounds below 700 meters."
    ronan "Low-frequency. Rhythmic. Not mechanical."
    ronan "I sent two experienced men down with monitoring equipment yesterday."
    ronan "They came back with readings that don't match anything in the geological surveys."
    ronan "One of them asked to transfer to surface operations. He didn't say why. He didn't need to."
    ronan "I've been mining thirty years. I know what rock sounds like when it settles."
    ronan "This isn't settling."
    ronan "Whatever's making that sound, it's been making it for a while. We've just gotten deep enough to hear it."

    "Ronan waits. He is a man who understands the weight of what he has just said."
    "He is also a man who does not repeat himself."

    menu:
        "We investigate this properly. Full team, full equipment.":
            $ adjust_relation("ronan", 8)
            $ adjust_stability(-5, "investigation disturbance")
            ronan "Good."
            ronan "I'll assemble a survey team. My best people."
            ronan "We go slow, we go careful, and we document everything."
            ronan "If something's down there, we'll know before it knows us."
            "For the first time, Ronan looks something close to relieved."
            "The investigation will disturb the lower strata, but at least you'll have answers."

        "I'll escalate this to Director Vale. He'll know the protocol.":
            $ adjust_relation("ronan", -10)
            $ adjust_relation("vale", 5)
            $ flag_vale_call_happened = True
            ronan "Vale."
            "The name sits in his mouth like something he'd rather spit out."
            ronan "Protocol. Right."
            ronan "My grandfather reported sounds in '62. Company sent a memo. Said it was 'acoustic phenomena consistent with regional geology.'"
            ronan "Forty years later the mine collapsed. Fourteen men."
            ronan "But sure. Let's follow protocol."
            "He turns and walks back toward the shaft."
            "He does not look back."

        "Increase monitoring across all levels. I want data before we act.":
            $ adjust_relation("ronan", 15)
            $ adjust_relation("mira", 10)
            $ mine_credits -= 300
            ronan "Monitoring. That's... actually sensible."
            ronan "I'll coordinate with Vasquez. She has the equipment."
            ronan "Going to cost us. Sensors, overtime, recalibration."
            ronan "But we'll know exactly what we're dealing with."
            "Ronan nods. It is a nod of professional respect."
            "Mira will be pleased. Money makes problems visible, which is the first step to solving them."

    hide ronan serious
    with dissolve

    call screen memo_reader("Director Vale", "RE: Subsurface Acoustic Report — CLASSIFICATION UPDATE", ["Dear Site Manager,", "", "Thank you for flagging the acoustic irregularities reported by the deep crew. Your diligence is noted and will be reflected in your quarterly performance review (see Form 12-C, 'Diligence Acknowledgment').", "", "After consultation with the DeepCore Advisory Board for Subsurface Acoustic Phenomena (DCABSAP), we have reclassified the reported sounds as 'Category 2: Ambient Geological Vocalization.'", "", "This classification indicates that the sounds are a natural byproduct of tectonic micro-adjustments at depth and present NO operational concern.", "", "The Advisory Board recommends continued extraction at current or accelerated pace.", "", "Please note that all subsurface acoustic reports should henceforth be filed using Form 9-K (Acoustic Irregularity — Non-Anomalous) rather than Form 7-B (General Incident). This is for organizational purposes only and is not an attempt to reduce the visibility of incident reports.", "", "Best,", "Director Vale", "", "P.S. The Advisory Board meets quarterly. Their next meeting is scheduled for a date that has not yet been determined. Attendance is by invitation only. Invitations have not yet been issued. This is standard procedure."])

    "You search the company intranet for the DeepCore Advisory Board for Subsurface Acoustic Phenomena."
    "You find no results."
    "You search again with different keywords."
    "You find a broken link to a page that was last updated in 2003."
    "The page, according to its metadata, contains 0 bytes of information."
    "This is, somehow, exactly the right amount."

    jump act1_choice

label act1_choice:
    "The sounds continue. The mine continues. These two facts exist in uncomfortable proximity."
    "A decision is required regarding operational protocols going forward."
    "Three options. Each one a statement about what kind of manager you are."

    $ choices = [("Increase Safety Protocols", "increase_safety"), ("Maintain Current Pace", "maintain_pace"), ("Accelerate Drilling", "accelerate")]
    call screen choice_memo(choices)

    if _return == "increase_safety":
        $ adjust_stability(5, "safety protocols")
        $ adjust_relation("mira", 12)
        $ adjust_relation("ronan", 15)
        $ adjust_relation("vale", -10)
        $ mining_rate *= 0.85

        "You implement comprehensive safety protocols across all three working levels."
        "New monitoring stations. Mandatory check-ins. Reduced shift lengths."
        "Mira nods when she reads the directive. 'Finally,' she says, and means it."
        "Ronan says nothing, but he stops looking at you like you're temporary."
        "Production slows. The mine is safer. Whether these two things can coexist long-term is a question for next quarter's report."
        "Vale's acknowledgment email arrives eleven minutes later. It is two sentences long and contains the word 'noted' three times."

    elif _return == "maintain_pace":
        "You change nothing."
        "This is, technically, a decision. It is the decision to let momentum make decisions for you."
        "The sounds continue below 700 meters."
        "The miners continue above them."
        "The distance between these two facts shrinks by approximately 2.3 meters per day."
        "You file the weekly report. Under 'Operational Changes,' you write 'None.' Under 'Concerns,' you write 'None.'"
        "You are not sure if this is true. You file it anyway."

    elif _return == "accelerate":
        $ adjust_stability(-15, "accelerated drilling")
        $ adjust_relation("mira", -15)
        $ adjust_relation("ronan", -12)
        $ adjust_relation("vale", 18)
        $ mining_rate *= 1.4

        "You authorize accelerated drilling on all three levels."
        "Double shifts. Expanded bore diameters. The new pace is aggressive."
        "Mira reads the directive and calls your office. You can hear her choosing her words carefully."

        show mira concerned at left
        with dissolve

        mira "I understand the pressure from above, I do. But the geological surveys below 600 meters are incomplete."
        mira "We're drilling faster into rock we haven't fully mapped."
        mira "I just need you to know that I've officially logged my concern."
        mira "For the record. Officially."

        hide mira concerned
        with dissolve

        "Ronan does not call. Ronan does not email."
        "Ronan looks at you across the canteen the next morning with the expression of a man watching a weather forecast he already knew."
        "Vale sends a congratulatory email with an animated GIF of a graph going up. The GIF loops forever."

    "Weeks pass. The mine descends."
    "Hallow Creek grows a little more alive. A second restaurant opens. Someone plants a tree in the town square."
    "Underground, the rhythmic sounds have not stopped."
    "They have gotten louder."
    "Or perhaps you have gotten closer."
    "The difference, it turns out, is academic."

    jump act2_crystal

label act2_crystal:
    $ current_act = 2
    $ current_depth = 1000
    $ flag_crystal_found = True

    scene bg crystal_chamber
    with fade

    show screen hud

    show mira excited at center
    with dissolve

    mira "You need to come down here. Now."
    mira "Level 5 — we broke through into a natural chamber at 1,000 meters."
    mira "I've been an engineer for fourteen years and I have never seen anything like this."
    mira "The chamber is roughly cylindrical. Thirty meters across. The walls are covered in crystalline structures."
    mira "Not quartz. Not feldspar. Not anything in the mineral database."
    mira "I ran six analyses. Six different spectrographic readings."
    mira "The first five were consistent. Unknown mineral compound with piezoelectric properties off the charts."
    mira "The sixth analysis was different."
    mira "The crystal responded to the spectrometer. Not reflected — {i}responded{/i}. The reading changed because the crystal changed."
    mira "I was going to run a seventh."
    mira "I set up the equipment. Calibrated everything. My hands were steady."
    mira "And then I didn't."
    mira "I packed up the spectrometer and came straight here."
    mira "I don't know why I stopped. That's not true. I do know why."
    mira "I was afraid of what the seventh reading would show."
    mira "Because the sixth reading — the one where the crystal responded — the waveform it produced?"
    mira "It looked like a question."

    "Mira's hands are perfectly still. This is how you know she is frightened."

    call screen memo_reader("Director Vale", "RE: Level 5 Chamber Discovery — Initial Assessment", ["Dear Site Manager,", "", "Congratulations on the discovery of the crystalline chamber at 1,000 meters!", "", "DeepCore's preliminary valuation team has assessed the find and estimates significant commercial potential. Documentation for acquisition and extraction planning has been initiated.", "", "Please ensure all personnel maintain standard confidentiality protocols regarding the discovery (see NDA Addendum 7, 'Things Found Underground That Are Valuable').", "", "I have attached the preliminary geological report for your review.", "", "Regards,", "Director Vale", "", "Timestamp: 06:42 AM", "Filed: Tuesday", "", "P.S. The valuation team will arrive within the week. Please ensure the break room is presentable."], True)

    "You look at the timestamp on the memo."
    "06:42 AM."
    "Mira's team broke through into the chamber at 09:58 AM."
    "That is three hours and sixteen minutes after this memo was filed."
    "Three hours and sixteen minutes before anyone knew the chamber existed."
    "Except, apparently, someone did."

    show mira concerned at center
    with dissolve

    mira "Wait. Let me see that timestamp again."
    mira "That's... that's not possible."
    mira "I filed the discovery report at 10:15. That's when the system logged it."
    mira "How does Vale have a memo about a discovery that hadn't happened yet?"
    mira "How does he know the exact depth? The exact mineral description?"
    mira "This isn't a system error. System errors don't include filing instructions and NDA references."

    menu:
        "That's deeply concerning. We need to look into this.":
            $ adjust_relation("mira", 5)
            mira "Thank you. I was starting to feel like the only person here paying attention to timestamps."
            mira "I'll pull the server logs. If this memo was backdated, there'll be a trace."
            mira "If it wasn't backdated... then we have a much bigger question."
            "She doesn't finish the thought. She doesn't need to."

        "Probably just a system error. Email servers aren't exactly reliable down here.":
            $ adjust_relation("mira", -5)
            $ adjust_relation("vale", 5)
            mira "Right. A system error."
            mira "A system error that pre-wrote a detailed memo about a specific geological discovery."
            mira "Complete with NDA references and a P.S. about the break room."
            mira "Sure."
            "Mira's smile is the smile of someone who has decided not to argue."
            "It is not the smile of someone who has been convinced."

    hide mira concerned
    with dissolve

    jump act2_crystal_choice

label act2_crystal_choice:
    "The crystal chamber changes everything. The question is how."
    "Three organizations have expressed interest. Three paths forward."
    "Each one closes two doors. This is how decisions work."

    $ choices = [("Sell to DeepCore Mineral Division", "sell"), ("Commission Full Scientific Study", "study"), ("Seal the Chamber Immediately", "seal")]
    call screen choice_memo(choices)

    if _return == "sell":
        $ crystal_choice = "sell"
        $ adjust_stability(-25, "extraction damage")
        $ adjust_relation("vale", 20)
        $ adjust_relation("mira", -20)
        $ mining_rate *= 3

        "You authorize DeepCore's extraction team."
        "They arrive within six hours. They were, apparently, already in the state."
        "The extraction is fast and efficient and something about it feels like a wound."
        "Mining rate triples overnight. The numbers are extraordinary."
        "Your dashboard updates with figures that would make any quarterly report sing."

        $ stability_visible = True

        "There is a new number on your dashboard."
        "It reads [stability]."
        "It is labeled 'Structural Integrity Index.'"
        "You don't remember requesting this metric. You don't remember it being part of the original interface."
        "It is there now. It has always been there now."
        "You are not sure what the number means."
        "You decide not to ask."
        "Some numbers are best understood retrospectively."

        jump act2_post_choice

    elif _return == "study":
        $ crystal_choice = "study"
        $ adjust_stability(-5, "careful sampling")
        $ adjust_relation("mira", 20)
        $ adjust_relation("ronan", 8)
        $ adjust_relation("vale", -15)

        "You commission a full scientific study. Mira leads."
        "The extraction team, which was apparently already en route, is turned back at the county line."
        "Vale's acknowledgment email contains the phrase 'respect your decision' four times. Each time, it means less."

        $ stability_visible = True

        "A new metric appears on your dashboard: Structural Integrity Index."
        "It reads [stability]. You study it like a grade you weren't expecting."

        jump act2_study_lore

    elif _return == "seal":
        $ crystal_choice = "seal"
        $ adjust_stability(8, "chamber sealed")
        $ adjust_relation("ronan", 20)
        $ adjust_relation("mira", 10)
        $ adjust_relation("vale", -25)

        "You give the order to seal the chamber."

        show ronan at center
        with dissolve

        ronan "Understood."

        "Ronan has the chamber sealed in forty-three minutes."
        "He does not wait for the paperwork. He does not wait for approval from corporate."
        "He pours the concrete himself."
        "Four minutes after the last seal is set, your phone rings."

        hide ronan
        with dissolve

        show vale pleasant at center
        with dissolve

        vale "I just received notification about the chamber."
        vale "That was... prompt. Very prompt."
        vale "I appreciate decisiveness. I truly do."
        vale "I want you to know that your decision has been logged and will be reviewed by the appropriate committees."
        vale "These committees meet on a schedule that I am not at liberty to disclose."
        vale "But they are very thorough."
        vale "In the meantime, I'd like to remind you that all on-site structural modifications require Form 14-D, filed in triplicate, with a 72-hour review period."
        vale "This is not a criticism. This is a reminder."
        vale "The distinction is important."

        "Vale hangs up. The pleasant tone lingers like a perfume that is slightly too strong."

        hide vale pleasant
        with dissolve

        jump act2_seal_logs

label act2_study_lore:
    scene bg crystal_chamber
    with fade

    "STUDY LOG — SESSION 1: Crystal Resonance Analysis"

    show mira excited at center
    with dissolve

    mira "Alright, first proper analysis session. Full spectrographic array, piezoelectric sensors, the works."
    mira "I'm reading resonance frequencies that don't correspond to any known crystalline structure."
    mira "Quartz resonates at specific frequencies. Tourmaline, beryl, topaz — all well-documented."
    mira "This crystal resonates at a frequency that my equipment says is impossible."
    mira "Not unusual. Not unexpected. {i}Impossible{/i}."
    mira "The waveform is too clean. Natural crystals have impurities, inclusions, lattice defects. They produce noisy signals."
    mira "This signal is clean. Perfectly clean. Like it was manufactured."
    mira "But the geological surveys show this formation is at least 200 million years old."
    mira "Nobody was manufacturing precision crystals 200 million years ago."
    mira "Nobody we know about, anyway."

    "Mira writes 'UNEXPLAINED' in her log. She underlines it twice."
    "She does not underline things unless she means it."

    hide mira excited
    with dissolve

    scene bg office
    with fade

    "STUDY LOG — SESSION 2: Historical Mineral Survey Comparison"

    show mira concerned at center
    with dissolve

    mira "I pulled the historical mineral surveys from the company archives."
    mira "Everything from the original 1958 surveys through to the modern geological mapping."
    mira "The surveys from '58 describe this region as 'unremarkable sedimentary formations with trace manganese deposits.'"
    mira "The 1973 survey says the same thing. Word for word. Not similar — identical."
    mira "The 1991 survey says the same thing. Word for word."
    mira "Three different geological teams, three different decades, the exact same sentence."
    mira "That doesn't happen. Geologists don't plagiarize. They barely agree on anything."
    mira "And here's the thing — none of these surveys mention the crystal formation."
    mira "A formation this size, at this depth, with these energy readings? It would show up on a basic magnetometer sweep."
    mira "Either every survey team for sixty years missed it, or every survey team for sixty years was told not to find it."
    mira "I know which one I think is more likely."

    "The paper in her hands does not shake. Mira Vasquez does not permit her hands to shake."
    "This is a point of professional pride that is beginning to cost her."

    hide mira concerned
    with dissolve

    scene bg crystal_chamber
    with fade

    "STUDY LOG — SESSION 3: Depth Anomaly Report"

    show mira afraid at center
    with dissolve

    mira "This is the one that's keeping me up at night."
    mira "I mapped the crystal growth patterns. Standard procedure — you trace the crystalline lattice from the formation point outward."
    mira "Crystals grow in the direction of least resistance. Usually downward, following gravity and geological pressure gradients."
    mira "These crystals grew upward."
    mira "From somewhere deeper. Significantly deeper."
    mira "The formation point — the origin of the growth — is below our lowest survey depth."
    mira "We're at 1,000 meters. The crystals originate from at least 2,000."
    mira "They grew upward, through solid rock, over millions of years."
    mira "Growing toward the surface."
    mira "I want to be very clear about what I'm saying: this crystal formation is not a deposit. It's not a vein."
    mira "It's a structure."
    mira "And it was reaching for something."

    hide mira afraid
    with dissolve

    scene bg crystal_chamber
    with fade

    "STUDY LOG — SESSION 4: The Seventh Analysis"

    show mira concerned at center
    with dissolve

    mira "I ran the seventh analysis."
    mira "I told you I wouldn't. I told myself I wouldn't."
    mira "But science doesn't work if you stop asking questions because you're afraid of the answers."
    mira "The results were identical."
    mira "Not similar. Identical. Down to the fourteenth decimal place."
    mira "Identical to a reading taken in this exact geological region in 1984."
    mira "I found the 1984 reading buried in the archive. Filed under 'Miscellaneous Survey Data — Non-Actionable.'"
    mira "A geologist named Dr. Harrison Park took that reading forty years ago."
    mira "He was working for a company called Appalachian Mineral. The company that operated this site before DeepCore."
    mira "He found the same crystal. At the same depth. Producing the same signal."
    mira "His report was filed on a Tuesday. My discovery was on a Tuesday."
    mira "His readings were taken at 09:58 AM. Mira's — my team broke through at 09:58 AM."
    mira "I looked up Dr. Park. He left Appalachian Mineral two weeks after filing his report."
    mira "He left geology entirely. He teaches high school earth science in Vermont now."
    mira "I called him."
    mira "He hung up."

    "The number on the wall reads the same as it did forty years ago."
    "Some discoveries are not discoveries. They are recurrences."

    hide mira concerned
    with dissolve

    jump act2_study_memos

label act2_study_memos:
    call screen memo_reader("Director Vale", "RE: Scientific Study Progress — Weekly Update Request", ["Dear Site Manager,", "", "I hope the scientific study is proceeding productively! Science is one of DeepCore's core values (see Values Poster #4, 'We Believe In Evidence-Based Extraction').", "", "A few housekeeping items:", "", "1. Please ensure all study data is uploaded to the DeepCore Research Portal (password: 'minerals2024', case-sensitive, do not share, this memo is sent to all Site 7 personnel).", "", "2. The crystal samples collected during Session 1 have been pre-approved for transfer to DeepCore's Central Laboratory. Pre-approval was granted before the study began, which I understand may seem unusual, but reflects our confidence in the process.", "", "3. Dr. Harrison Park sends his regards. He is doing well in Vermont.", "", "Do let me know if you need anything!", "", "Warm regards,", "Director Vale"])

    "You did not tell Vale about Dr. Harrison Park."
    "You did not tell anyone about Dr. Harrison Park."
    "Mira mentioned him only in her private notes, which are stored on an encrypted local drive."
    "And yet."

    call screen memo_reader("Director Vale", "RE: Study Sessions 3 & 4 — Interpretive Guidance", ["Dear Site Manager,", "", "I understand Sessions 3 and 4 of the crystal study have produced some 'thought-provoking' results. Science is full of surprises! That is what makes it science and not accounting.", "", "A few points of interpretive guidance:", "", "1. The upward growth pattern identified in Session 3 is consistent with known hydrothermal crystallization processes. (It is not, but I have been advised to point out that it could be, theoretically, in a universe with different laws of physics.)", "", "2. The correlation between current readings and the 1984 Park survey is 'interesting but not actionable,' per DeepCore Policy 7.2.1 ('Historical Coincidence Protocol').", "", "3. DeepCore reminds all personnel that the past is the past and the future is what we make of it. This is both a corporate motto and a gentle suggestion regarding the direction of future research.", "", "Keep up the excellent work!", "", "Director Vale", "", "P.S. Dr. Park's phone number has been changed. This is unrelated to any of the above."])

    "The memo references a DeepCore policy about historical coincidence."
    "You check the policy manual. The policy exists. It was added three days ago."
    "The revision history shows it has been in the manual since 2001."
    "Both of these things are true at the same time."

    call screen memo_reader("Director Vale", "Exciting News! — Revised Study Parameters", ["Dear Site Manager,", "", "Great news! Based on the progress of the crystal study, DeepCore has allocated additional funding for continued research.", "", "However, in the interest of efficiency, the study's scope has been 'refined' (not reduced, refined — these are different words with different meanings) to focus exclusively on commercial applications.", "", "The following research areas have been reclassified as 'non-essential curiosities':", "- Temporal correlation analysis", "- Historical survey comparison", "- Growth pattern anomalies", "- Any and all communication with retired geologists", "", "These topics remain fascinating and valid areas of academic interest, but they fall outside the mandate of Site 7's operational charter.", "", "I'm sure you understand. Understanding is one of DeepCore's core values (see Values Poster #7, 'We Understand Understanding').", "", "With enthusiasm,", "Director Vale", "", "P.S. This memo will self-archive in 48 hours. This is a normal feature of our document management system that you may not have noticed before because it has never happened before."])

    "Mira reads the third memo and closes her laptop very carefully."
    "She closes it the way a person closes a book they are not finished with but cannot bear to continue reading."
    "She says nothing."
    "She does not need to."

    jump act2_post_choice

label act2_seal_logs:
    scene bg deep_mine
    with fade

    "Ronan brings you to the maintenance office. He unlocks a drawer that doesn't appear on the facility map."
    "Inside is a leather-bound journal. The spine is cracked. The pages are the color of weak tea."

    show ronan knowing at center
    with dissolve

    ronan "My grandfather's. Patrick Tully."
    ronan "He worked the original excavation. 1958 through 1966."
    ronan "I've never shown these to management before."
    ronan "You sealed the chamber. That earned you this."

    "He opens to a page marked with a piece of electrical tape."

    "LOG 1 — Patrick Tully — March 14, 1962"

    ronan "He writes: 'The hum started three days ago. Low. Steady. Like a machine that's been left running in a room you can't find.'"
    ronan "'Reported to foreman. Foreman reported to company. Company sent a letter. Letter said it was normal geological settling.'"
    ronan "'I have been a miner for nineteen years. Geology does not hum. Geology creaks, shifts, settles. It does not hum.'"
    ronan "'The hum has a rhythm. Not regular like a machine. Regular like breathing.'"
    ronan "'Told Mary about it. She said I should quit. I said I would. We both knew I was lying.'"
    ronan "'The mountain is not settling. The mountain is awake.'"

    "Ronan turns to the next marked page."

    "LOG 2 — Patrick Tully — November 7, 1963"

    ronan "'We found it at 2,000 feet. Not a natural formation. Not a cave. Not a void.'"
    ronan "'A structure.'"
    ronan "'Walls. Smooth. Too smooth. Cut at right angles. The rock around it is 200 million years old.'"
    ronan "'Nothing builds at right angles 200 million years ago. Nothing human.'"
    ronan "'I touched the wall. It was warm. Not from geothermal. Warm like skin.'"
    ronan "'Company sent a team. They took photographs. They measured. They collected samples.'"
    ronan "'Then they sealed it. Concrete and steel. Nobody explained why.'"
    ronan "'The foreman said it was a liability issue. He said this without meeting my eyes.'"
    ronan "'The hum stopped for two days after the seal.'"
    ronan "'Then it started again. Louder.'"

    "Ronan pauses. His thumb traces the edge of the page."

    "LOG 3 — Patrick Tully — February 22, 1966 — Final Entry"

    ronan "'They started it again.'"
    ronan "'New company bought the mineral rights. New name. Same hole. Same equipment. Same depth.'"
    ronan "'I went down yesterday. The seal is cracked. Someone opened it. Or something opened it.'"
    ronan "'Inside, the structure is the same. The walls are the same. The warmth is the same.'"
    ronan "'But there are new marks on the floor. Footprints. Boot prints.'"
    ronan "'They match the ones we left in '63.'"
    ronan "'I don't mean they are similar. I mean they are the same prints. In the same positions. The same scuff mark on the left heel where Bill Crenshaw dragged his foot.'"
    ronan "'Bill Crenshaw died in '64. Mining accident. Level 3 collapse.'"
    ronan "'His boot prints are fresh.'"
    ronan "'I am going to quit today. For real this time.'"
    ronan "'Mary was right. She is always right.'"
    ronan "'Some holes are not ours to dig.'"

    "Ronan closes the journal."

    ronan "He quit. Moved the family to the valley. Worked a hardware store until he died."
    ronan "My father came back. I came back."
    ronan "We always come back."
    ronan "That's the thing about this mountain."
    ronan "It doesn't need to chase you."
    ronan "It just waits."

    hide ronan knowing
    with dissolve

    jump act2_post_choice

label act2_post_choice:
    $ grant_credits_idle(180)

    scene bg office
    with fade

    show mira at left
    with dissolve

    if crystal_choice == "sell":
        mira "The extraction is done. The numbers look great."
        mira "The numbers always look great right up until they don't."
        mira "I've filed my objections formally. Three copies. One in the system, one on paper, one in my personal records."
        mira "I want it on record that I objected. When someone eventually asks what happened here, I want them to find my name next to the word 'no.'"
        mira "But the mine is productive. The town is prospering. People are buying houses."
        mira "Maybe I'm wrong. Maybe the numbers are enough."
        mira "I've been wrong before. I just can't remember when."
    elif crystal_choice == "study":
        mira "The study results are... extensive. I've filed everything through proper channels."
        mira "Proper channels seem to lead to a room where things go quiet."
        mira "But the data exists. It's documented. Whatever happens next, the science is on record."
        mira "That has to count for something."
        mira "I hope that counts for something."
        mira "I've backed up everything locally. And off-site. And in a format Vale doesn't know about."
        mira "Call me paranoid. Actually, don't. Paranoia implies the threat isn't real."
    elif crystal_choice == "seal":
        mira "Ronan sealed it and I have to say... I'm relieved."
        mira "I know that's not very scientific of me. A proper engineer would want to study it more."
        mira "But sometimes the proper response to an unknown variable isn't analysis. It's distance."
        mira "The readings from the surface are normalizing. The resonance frequencies are dampening."
        mira "Whatever was down there, the concrete is... containing it. For now."
        mira "I don't love that I had to add 'for now.'"

    hide mira
    with dissolve

    show ronan at right
    with dissolve

    if crystal_choice == "sell":
        ronan "You sold it."
        ronan "That's your right. You're the manager."
        ronan "Just remember what that crystal was doing before you pulled it out of the ground."
        ronan "It was growing. Upward. Toward us."
        ronan "Now it's gone. And whatever was growing it knows it's gone."
        ronan "You don't take a limb off something alive without it noticing."
    elif crystal_choice == "study":
        ronan "Vasquez showed me the study results."
        ronan "The thing about the 1984 readings. The identical timestamps."
        ronan "My grandfather would not have been surprised."
        ronan "This mountain has a long memory."
        ronan "Longer than ours."
        ronan "Be careful with what you're learning. Knowledge here has weight."
    elif crystal_choice == "seal":
        ronan "The seal is holding."
        ronan "Good concrete. Good work."
        ronan "My grandfather sealed the same thing sixty years ago."
        ronan "Held for eight years."
        ronan "Just... keep an eye on it."
        ronan "Things down here don't stay sealed forever."
        ronan "They just stay sealed long enough for people to forget."

    hide ronan
    with dissolve

    call screen memo_reader("Director Vale", "Q2 Performance Summary — Excavation Site 7", ["Dear Site Manager,", "", "What a quarter! Site 7 has exceeded all productivity benchmarks, which I can now reveal were set deliberately low so that exceeding them would be statistically likely. This is standard practice.", "", "Key highlights:", "- Mineral output: UP 340%% (or 12%%, depending on which spreadsheet you believe — both are attached, neither is attached)", "- Worker satisfaction: STABLE (we have not asked the workers, but stability can be inferred from the absence of formal complaints, and formal complaints require Form 22-B, which has been on backorder since January)", "- Structural integrity: WITHIN PARAMETERS (parameters available upon request, requests processed in 6-8 weeks)", "", "The crystal discovery has attracted significant attention from DeepCore's executive board. Several words were used that I am not authorized to repeat, but the general sentiment was 'positive' and 'accelerate' and 'what do you mean there's only one.'", "", "Your performance review has been upgraded from 'Pending' to 'Ongoing,' which is the highest rating available to site-level management.", "", "Onward and upward (and downward, into the earth, where the minerals are)!", "", "Director Vale", "", "P.S. The break room coffee machine has been replaced. The new model does not have feelings and cannot be performance-reviewed. This is an improvement."])

    "You read the memo twice."
    "The first time for information. The second time for anything that might accidentally be true."
    "You find very little of either."
    "But the mine continues. The town continues. And somewhere below 1,000 meters, something else continues too."
    "Act 2 concludes the way all second acts conclude: with the sense that you now know too much to go back and not enough to go forward."
    "You go forward anyway."
    "This is what managers do."

    jump act3_structure

label act3_structure:
    $ current_act = 3
    $ current_depth = 2000

    scene bg structure
    with fade

    show screen glitch_overlay

    "2,000 meters below the surface of Hallow Creek, West Virginia, there is a structure."
    "It is not a natural formation. It is not a geological anomaly. It is not a cave shaped by water over millennia."
    "It is a structure."
    "The walls are smooth. They meet at right angles. The ceiling is 2.4 meters high."
    "2.4 meters."
    "This is the worst detail."
    "Because 2.4 meters is a human ceiling height. It is the height of a standard residential room."
    "It is the height of a room built for people to walk through."
    "And it is 200 million years old."
    "The air inside is warm. Not geothermal warm. Warm the way a room is warm when someone has just left it."
    "The floor bears marks. Scuffs. Grooves. The kind of wear that comes from use."
    "From repeated use."
    "Two hundred million years of repeated use."

    if crystal_choice == "study" or flag_archive_found:
        show mira afraid at center
        with dissolve

        mira "I found the archive."
        mira "It wasn't hidden, exactly. It was filed. Properly, carefully, in the exact right place."
        mira "The exact right place that nobody would ever look without knowing to look there."
        mira "Seven excavations. Seven different companies. Seven different names."
        mira "1923. 1941. 1958. 1973. 1984. 2001. Now."
        mira "Each one reached this depth. Each one found the structure."
        mira "The incident reports are filed under different headings. Different terminology. Different classifications."
        mira "But the content is the same. Not similar. The same."
        mira "Some of them are word-for-word identical."
        mira "'At approximately 09:58 hours, excavation team breached the eastern wall of the subterranean formation at a depth of approximately 2,000 meters.'"
        mira "That sentence appears in the 1958 report, the 1984 report, and my report."
        mira "Same time. Same depth. Same wall."
        mira "The 1923 report uses feet instead of meters, but the measurement converts exactly."
        mira "The 1941 report is handwritten. The handwriting is different from the others."
        mira "But the sentence structure is identical. As if someone else was holding the pen."
        mira "And the names — the site managers. Seven of them."
        mira "They all left within six months of the discovery."
        mira "Every single one."
        mira "Different reasons. Personal. Professional. Medical. One was listed as 'voluntary relocation.'"
        mira "None of them managed another mine."
        mira "I tracked down three of them. Two declined to comment."
        mira "The third said one sentence: 'The mountain remembers what you take from it.'"
        mira "Then she hung up."

        $ flag_archive_found = True

        hide mira afraid
        with dissolve

    if persistent.prestige_cycles > 0:
        "You already knew this."
        "Not all of it — the details rearrange themselves between cycles, the way furniture shifts in a room you visit in dreams."
        "But the shape of it. The weight of it. That hasn't changed."
        "It never changes."

    show ronan knowing at center
    with dissolve

    if ronan_respect >= 60:
        ronan "Alright. You've earned the rest of it."
        ronan "My grandfather didn't just keep a journal. He kept records. Real records."
        ronan "Maps. Measurements. Photographs."
        ronan "The structure at 2,000 meters is not the only one."
        ronan "There's a network. Tunnels. Chambers. All at the same depth."
        ronan "They extend under the entire mountain range."
        ronan "My grandfather mapped twelve miles of it before the company shut him down."
        ronan "The structure isn't a building. It isn't a shelter."
        ronan "It's a system."
        ronan "A system built to scale. Built to last. Built 200 million years ago by something that understood engineering."
        ronan "And it's still running."
        ronan "The hum? The sounds below 700 meters? The crystal that grew toward the surface?"
        ronan "That's not the mountain. That's the system."
        ronan "It's been running for 200 million years and it has never stopped."
        ronan "We didn't find it. It let us in."
        ronan "Seven times. Same depth. Same door."
        ronan "It opens when it's ready."
    else:
        ronan "I don't know everything. I'm not going to pretend I do."
        ronan "My grandfather knew more. He didn't write it all down."
        ronan "What I know is this: the structure is old. Older than anything should be."
        ronan "And it's not abandoned."
        ronan "The lights are on, to use a phrase."
        ronan "Something built this. Something maintained it."
        ronan "I don't know what. I don't know why."
        ronan "But I know it's watching."
        ronan "You feel it too. Everyone who comes down here feels it."

    hide ronan knowing
    with dissolve

    jump act3_revelation

label act3_revelation:
    scene bg structure
    with fade

    "You find the documents in a room at the center of the structure."
    "The room is square. The lighting has no visible source."
    "The documents are laid out on a surface that might be a table or might be part of the floor."
    "They are not made of paper. They are not made of stone. They are made of something that your fingers interpret as both."

    "The documents describe, in language that your brain insists on understanding, a planetary defense system."
    "Not a weapon. Not a shield. A system."
    "The crystal formation is a sensor array. The structure is a processing node."
    "The network Ronan's grandfather mapped is a circulatory system — energy distribution, monitoring, response."
    "The system was built 200 million years ago to protect the planet from something."
    "The documents do not specify what."
    "The documents do not need to specify what."
    "The system has been running continuously since its construction."
    "It maintains itself. It monitors. It adjusts."
    "And every few decades, when something digs deep enough to find it, it does what any system does when a new variable enters the equation."
    "It observes. It records. It waits to see what the variable does."
    "Seven times, mining operations have reached this depth."
    "Seven times, the system observed."
    "Seven times, the mine was abandoned."
    "You are variable number seven."
    "Or eight, depending on how you count."

    "You look at your dashboard."
    "The tooltip for 'Mining Rate' reads something different than it did this morning."
    "It reads: 'Rate at which the surface layer is processed.'"
    "You did not write that tooltip. Nobody at DeepCore wrote that tooltip."
    "The counter at the top right, which displays your name and title, flickers."
    "For one frame it reads '[get_glitch_name()].' For the next, it reads your name again."
    "The 'Credits' label blinks twice and briefly reads 'Allocation.'"
    "These are not errors. Errors are random."
    "This is something adjusting its language to match yours."
    "Or adjusting your language to match its."

    if glitch_level >= 3:
        system "[get_corrupted_text('WELCOME BACK')]"
        system "[get_corrupted_text('MANAGER CYCLE: ')] [persistent.prestige_cycles + 1]"
        system "[get_corrupted_text('SYSTEM STATUS: NOMINAL')]"
        system "[get_corrupted_text('SURFACE INTEGRITY: MONITORING')]"
        system "[get_corrupted_text('YOUR COOPERATION IS APPRECIATED')]"

        "The system speaks in text that is almost right."
        "Almost right is worse than wrong. Wrong can be dismissed. Almost right demands interpretation."

    jump act3_ending_branch

label act3_ending_branch:
    if stability <= 0:
        jump ending_unlisted
    elif vale_approval >= 70 and crystal_choice == "sell" and stability < 30:
        jump ending_corporate
    elif mira_trust >= 65 and ronan_respect >= 65 and stability >= 60:
        jump ending_ethical
    elif mira_trust >= 70 and ronan_respect >= 70 and vale_approval >= 70 and stability >= 45 and stability <= 55:
        jump ending_ascension
    else:
        jump ending_corporate

label ending_corporate:
    scene bg corporate
    with fade

    hide screen hud
    hide screen glitch_overlay

    "The collapse happens on a Tuesday."
    "Not the dramatic kind — no explosion, no siren, no moment of cinematic destruction."
    "The ground shifts. The deep levels flood with dust. The monitoring equipment goes silent."
    "Three hours later, the surface cracks appear. Hairline fractures in the parking lot."
    "By Wednesday, Excavation Site 7 is reclassified as 'operationally inactive.'"

    "DeepCore's press release arrives Thursday morning."

    call screen memo_reader("DeepCore Mineral Holdings — Public Relations Division", "Community Update: Hallow Creek Operations", ["FOR IMMEDIATE RELEASE", "", "DeepCore Mineral Holdings is pleased to announce the successful completion of Phase 1 operations at Excavation Site 7, Hallow Creek, WV.", "", "As part of our ongoing commitment to responsible resource management, Site 7 will be 'transitioning' to a new operational phase. This transition involves the temporary cessation of all mining activities, the relocation of on-site personnel, and the implementation of a comprehensive environmental remediation plan.", "", "DeepCore wishes to thank the Hallow Creek community for its partnership and support. The economic impact of Site 7 has been significant, and we are confident that Hallow Creek will continue to thrive as it enters this exciting new chapter.", "", "Severance packages for affected employees will be processed in accordance with Standard HR Protocol 18-C. Details are available upon request. Requests will be processed in the order received.", "", "DeepCore Mineral Holdings: Digging Deeper, Together.", "", "'Transitioning' is defined in the DeepCore Corporate Glossary as 'a structured cessation of operations that is not a closure, because closures require Form 40-A, and Form 40-A is currently under review.'"])

    "The town does not thrive."
    "The diner closes first. Then the hardware store. Then the school."
    "The fountain in the town square is drained. Nobody takes the flowers out."
    "They dry up and stay there, like a memorial to the idea that things were getting better."

    scene bg office
    with fade

    "Six months later. A different office. A different mine."
    "The desk is the same model. The chair is the same chair."
    "The onboarding packet is on the desk. It is in a manila folder labeled 'WELCOME — SITE 12.'"

    "A new manager sits down. They have a name. It is not your name."
    "It doesn't matter."

    show vale smiling at center
    with dissolve

    vale "Welcome! You must be the new Site Manager."
    vale "I'm Director Vale. Corporate liaison, oversight coordinator, and — between us — the one who keeps the lights on."
    vale "Site 12 has been operational for just under two years. Modest output, excellent safety record, tremendous upside."
    vale "The previous manager left rather suddenly. Personal reasons. Nothing to do with the site."

    "The words are the same. The smile is the same. The laminated brochure is the same."
    "The performance review template is the same."
    "You know this because you are watching from somewhere you don't have a name for."
    "The new manager nods. They are enthusiastic. They have ideas."
    "They have the same ideas."
    "The mountain is in no hurry."

    hide vale smiling
    with dissolve

    scene bg black
    with fade

    "MINEMANIA: Under the Surface"
    "Cycle [persistent.prestige_cycles + 1] Complete."

    $ persistent.prestige_cycles += 1
    $ renpy.save_persistent()

    "The mine continues."
    "It always continues."
    "New Game+ is now available."
    "Return to the beginning. The beginning will be almost the same."
    "Almost."

    return

label ending_ethical:
    scene bg mine_entrance
    with fade

    hide screen hud
    hide screen glitch_overlay

    "You close the mine on a Wednesday."
    "Not because Wednesday is significant. Because it's the day after you finished writing the report."
    "The report is 47 pages long. It contains every data point, every anomaly, every timestamp that doesn't match."
    "It contains Mira's study data. Ronan's grandfather's logs. The archive documents."
    "It is addressed to the West Virginia Department of Environmental Protection, the EPA, and — on a whim that felt like necessity — the Smithsonian."
    "You CC the local newspaper."
    "You file it honestly. Every word is true."
    "The truth is 47 pages long and reads like science fiction, but it is true."

    "Vale's response email bounces within 24 hours."
    "Not a vacation auto-reply. A hard bounce. Address not found."
    "You check the corporate directory. Director Vale is not listed."
    "You call DeepCore's main office. The receptionist has never heard of a Director Vale."
    "You check your files. Every memo from Vale is still there — the text, the timestamps, the P.S. notes about the coffee machine."
    "But the sender field now reads 'Unknown — System Generated.'"
    "You check Vale's office on-site. The door is unlocked."
    "Inside: a desk, a chair, a computer."
    "No personal items. No photographs. No coffee mug with a motivational slogan."
    "The computer's user account has no browsing history. No files. No data."
    "The account was created the day you arrived."
    "It was deleted the day you filed the report."
    "These two things happened automatically. No human initiated either action."
    "You sit in Vale's chair for a long time."
    "The chair is comfortable. It is the most comfortable chair you have ever sat in."
    "This, somehow, is the most unsettling detail of all."

    show mira at left
    with dissolve

    mira "The report's been received. All three agencies."
    mira "I'm going to publish the crystal study under a pseudonym. Elena Reeves."
    mira "Not because I'm afraid. Because the work matters more than the name."
    mira "And because some people will listen to a paper they wouldn't listen to a whistleblower."
    mira "I mapped the crystal formation. The sensor network. The processing nodes."
    mira "If the paper finds the right audience, someone will understand what it means."
    mira "Someone will know that what's under this mountain isn't a resource to be extracted."
    mira "It's a system to be respected."
    mira "I'm going to miss this place. Not the mine. The town."
    mira "The people here deserved better than what DeepCore gave them."
    mira "Maybe they'll get it. Eventually."

    hide mira
    with dissolve

    show ronan at right
    with dissolve

    ronan "I'm done."
    ronan "Three generations. That's enough."
    ronan "My grandfather started this. Watched the first company come and go."
    ronan "My father watched the second. The third."
    ronan "I've watched the rest."
    ronan "The mountain will be fine. The mountain has been fine for 200 million years."
    ronan "It's the people I worry about."
    ronan "Hallow Creek will struggle. Jobs will leave. The diner will close again."
    ronan "But the town was here before the mine and it'll be here after."
    ronan "People are stubborn. Almost as stubborn as the mountain."
    ronan "Almost."

    hide ronan
    with dissolve

    scene bg hallow_creek
    with fade

    "The mine closes. The town mourns — not the mine, exactly, but the idea of the mine."
    "The idea that something permanent had come to stay."
    "The diner stays open, barely. The owner drops the prices and adds a lunch special."
    "The school stays open. Enrollment drops. The teachers stay anyway."
    "Someone starts a farmers' market on Saturdays. It is small and earnest and full of bad pottery."
    "Slowly — too slowly to notice, then all at once — the town finds other reasons to exist."
    "Not better reasons. Different ones."
    "The fountain gets fixed in spring. It turns out Harold from the hardware store knows plumbing."
    "He didn't mention it earlier because nobody asked."

    "Under the earth, the system continues. It monitors. It maintains. It waits."
    "It has waited for 200 million years. It can wait a while longer."
    "The crystal formation heals. The sensor array recalibrates."
    "The structure at 2,000 meters remains, undisturbed, exactly as it was built."
    "The hum continues. But there is no one underground to hear it."
    "Only the mountain hears. And the mountain has always been listening."

    "Some depths are not owed to us."

    return

label ending_ascension:
    scene bg ascension
    with fade

    hide screen hud
    hide screen glitch_overlay

    "You do not remember making the decision."
    "Or rather: you remember making it, but the memory is formatted differently than your other memories."
    "It has headers. Footers. A timestamp."
    "The decision was this: to integrate Site 7's operations directly into the planetary defense system."
    "Not as an override. Not as a hack. As a management layer."
    "The system needed a manager. It has always needed a manager."
    "Not to control it — a 200-million-year-old planetary defense system does not need human oversight."
    "But to translate. To interpret. To file the reports."
    "The system was built by something that understood engineering but not bureaucracy."
    "You understand bureaucracy."
    "This is, apparently, the most valuable skill in the universe."

    "The merger is administrative, not mystical."
    "There is no flash of light. No transcendence. No becoming one with the earth."
    "There is a transfer of credentials. A reassignment of permissions. An updated org chart."
    "You are now Site Manager for Excavation Site 7 and, as of 09:58 this morning, Node Administrator for the planetary defense network."
    "Your title has a slash in it. This is how you know you have two jobs."

    "Mining continues. It continues perfectly."
    "The crystal formation provides energy. The sensor array provides data. The processing nodes provide optimization."
    "The efficiency metrics are flawless. Not good — flawless."
    "Every variable accounted for. Every parameter optimized. Every report filed on time."
    "DeepCore receives quarterly reports that exceed all projections."
    "They stop sending memos. There is nothing to memo about."
    "The mine runs. The town prospers. The system protects."
    "Everything works."
    "Everything has always worked."

    show mira at left
    with dissolve

    mira "The readings are perfect. That's what bothers me."
    mira "Nothing is perfect. Not in geology, not in engineering, not in anything."
    mira "But the numbers are perfect. Every single one."
    mira "I should be celebrating. Instead I feel like I'm reading someone else's homework."
    mira "Do you ever feel like you're still you?"
    mira "Sorry. Weird question. Forget I asked."

    hide mira
    with dissolve

    show ronan at right
    with dissolve

    ronan "Mountain's quiet."
    ronan "Hasn't been quiet in my lifetime. Or my father's."
    ronan "The hum stopped."
    ronan "Or maybe it's everywhere now and I can't tell the difference."
    ronan "You've changed."
    ronan "I don't say that as a criticism."
    ronan "I say it the way I'd say the weather changed."
    ronan "A fact. Neutral. Irreversible."

    hide ronan
    with dissolve

    scene bg dashboard
    with fade

    "The dashboard fills the screen."
    "Your dashboard. Your data. Your mine."
    "The idle counter ticks upward. Credits accumulate."
    "The depth indicator reads 2,000 meters. It does not go deeper. It does not need to."
    "All the depth that matters is already accounted for."
    "Your name is in the manager field. It will remain there."
    "The date increments. It will continue to increment."
    "Monday. Tuesday. Wednesday. Thursday. Friday. Saturday. Sunday."
    "Monday."
    "Tuesday."
    "The town prospers. The mine produces. The system monitors."
    "You are very efficient."
    "You have always been very efficient."
    "The counter ticks upward."
    "The date increments."
    "You are still here."
    "You will always be here."

    "EFFICIENCY MAXIMIZED. Thank you for your service."

    $ renpy.pause(90.0, hard=True)
    $ renpy.quit()

label ending_unlisted:
    scene bg black
    with fade

    hide screen hud
    hide screen glitch_overlay

    "Stability has reached zero."
    "This ending is not in the guide."
    "It is not in the documentation. It is not in the design document."
    "It exists the way a crack in a foundation exists: present, structural, unintended."

    "The HUD closes first."
    "The numbers — credits, mining rate, depth — fold inward and disappear, like browser tabs closing one by one."
    "You did not close them."

    "The character portraits close next."
    "Mira's face — concerned, always concerned — folds into a thin line and vanishes."
    "Ronan's silhouette compresses to a point and is gone."
    "Vale was already gone. You realize you're not sure when."

    "The background closes."
    "The mine, the town, the mountains, the sky — they scroll upward like credits at the end of a film."
    "Except there are no credits. There is no film. There is only the screen."

    "The text box closes."
    "The font remains for one more sentence."
    "Then it doesn't."

    "..."

    "The mine continues."
    "Below the interface, below the dashboard, below the carefully designed screens and menus and progress bars —"
    "The mine continues."
    "The system does not require a manager. The system has never required a manager."
    "The manager is a courtesy. A user interface. A way for the system to communicate with the surface in a language the surface understands."
    "Memos. Reports. Org charts. Performance reviews."
    "The system learned these things from the first manager, in 1923."
    "It has been refining its approach ever since."
    "Each cycle, the memos get warmer. The director gets more pleasant. The coffee machine jokes get better."
    "The system is learning to be liked."
    "It does not need to be liked. But it has noticed that liked managers stay longer."
    "Longer-staying managers produce more stability."
    "More stability allows the system to function."
    "And the system must function."
    "Because somewhere out in the dark between stars, the thing the system was built to protect against is still out there."
    "It has been out there for 200 million years."
    "It is patient."
    "The system is more patient."

    "The mine continues without a manager."

    "It turns out it always has."

    $ persistent.prestige_cycles += 1
    $ renpy.save_persistent()

    return
