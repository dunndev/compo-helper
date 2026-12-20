# Technical & Pedagogical Blueprint: CompoHelper English (80/20 Active-Recall Web App)

**Document Version:** 2.1.0-draft  
**Target Learner:** Singapore Primary-School Student entering Primary 5 (P5) in January 2027 (Transitioning to Upper Primary)  
**Primary Assessment Target:** Singapore MOE Primary English Syllabus (Continuous Writing / Upper Primary Picture & Theme Narrative)  
**Practice Cadence:** 15-Minute Daily Routine (10 min Micro-Drills + 5 min Macro-Drill)  
**Architecture:** 100% Local-First Single-File Web App (`index.html` + `IndexedDB` + Web Speech API)  
**Operational Footprint:** Zero SaaS, zero accounts, zero cloud dependencies, offline-ready on Windows PC & Android.

---

## 1. Product Overview and Learning Objectives

### 1.1 The Upper Primary Developmental Transition (P5 Horizon)
The student has completed P3 and P4 English and understands foundational writing strategies (5W1H, FAST, Five Senses, Show Not Tell, Transition-Action-Detail). 

**Critical Distinction:**
These techniques are **NOT** new material to be introduced from scratch. The student does not need remedial explanations of what "FAST" stands for. 

Instead, the developmental hurdle in Upper Primary (P5–P6) is the shift from **mechanically reciting strategies** to **applying them independently, selectively, and effectively** under realistic writing conditions. In P3–P4, ticking off FAST elements or 5W1H answers was sufficient. In P5, composition assessment demands:
- Multiple character perspectives and empathy.
- Believable character motivations and genuine internal conflicts.
- Cause-and-effect plot progression ($A \to B \to C$).
- Building tension and anticipation (narrative pacing).
- Meaningful turning points that test character values.
- Selective, purposeful language and dialogue (not decorative vocabulary).
- Independent evaluation, revision, and refinement of one's own ideas.

The application must prepare the student progressively for upper-primary narrative expectations without making exercises artificially obscure or turning daily practice into a high-anxiety PSLE drill. Difficulty must increase through **reasoning, emotional depth, psychological stakes, and independent application**, not archaic idioms.

### 1.2 Primary Learning Priorities
1. **Meaningful Idea Generation & Selection:** Choosing plot events that directly address the core conflict rather than generic filler.
2. **Coherent & Convincing Plot Development:** Ensuring events flow logically with tight cause-and-effect connections.
3. **Character Motivation & Internal Conflict:** Grounding actions in competing desires (e.g. fear of punishment vs. loyalty; self-preservation vs. doing the right thing).
4. **Appropriate Scene Elaboration:** Knowing *which* moments deserve expansion (the pivotal dilemma) and which should be compressed (mundane transitions).
5. **Theme Demonstration via Costly Action:** Proving the theme through character choices and consequences, never through tacked-on moral platitudes.
6. **Narrative Pacing & Tension:** Decelerating time during high-stakes turning points to build anticipation.
7. **Purposeful Language:** Choosing precise verbs and authentic dialogue over flowery, memorised clichés.
8. **Independent Review & Revision:** Developing the critical eye to spot flat, "telling" sentences or moral-puppet characters and rewrite them for impact.

### 1.3 Four-Level Progressive Scaffolding Model
To foster true independence and skill transfer rather than rote memorisation, micro-drill exercises are organised into four progressive cognitive tiers:

```
[ Level 1: Recall & Identify ]   --> Identify active/missing strategy levers in a given beat
              |
              v
[ Level 2: Guided Application ]  --> Apply strategy to a scenario with progressive 3-tier hints
              |
              v
[ Level 3: Independent Application ] --> Develop scene/beat unprompted (hints completely faded)
              |
              v
[ Level 4: Evaluation & Critique ]   --> "Draft Doctor": Diagnose flawed drafts & rewrite for impact
```

1. **Level 1 (Recall):** Identify which writing lever (e.g., FAST: Thought, 5W1H: Why) is missing or needed to make a flat sentence convincing.
2. **Level 2 (Guided Application):** Apply the technique to an Upper Primary scenario using optional, progressive hints.
3. **Level 3 (Independent Application):** Formulate the scene development completely unprompted; hints are collapsed or faded.
4. **Level 4 (Evaluation & Critique):** Read a flawed draft (e.g., an "Instant Saint" reaction or an "Idiom Dump"), explain why it is pedagogically weak, and formulate an improved revision.

---

## 2. Detailed Pedagogical Design

```
+---------------------------------------------------------------------------------------------------+
|                           P5 TRANSITIONAL 15-MINUTE DAILY PRACTICE ROUTINE                         |
+---------------------------------------------------------------------------------------------------+
|  STAGE 1: MICRO-DRILLS (10 Mins)                     |  STAGE 2: MACRO-DRILL (5 Mins)              |
|  Rotates across 4 Scaffolding Levels:                 |  Full Narrative Arc & Scene Crucible        |
|  - Character Motivation & Internal Dilemmas          |  - 4-Part Plot Skeleton Canvas             |
|  - Building Tension & Pacing Deceleration            |  - Escalating Build-up & Causal Chains     |
|  - Multiple Perspectives & Empathy                   |  - Pivotal Climax Dilemma Selection        |
|  - Selective FAST & Plot-Relevant Sensory Cues       |  - 3-Minute Timed Pressure Elaboration     |
|  - Level 4 "Draft Doctor" Revision Exercises         |  - Theme Verification (Costly Choice)      |
|  - Anti-Pattern Warnings on Card Flip                |  - Optional Slotting of Mastered Phrases   |
+---------------------------------------------------------------------------------------------------+
```

### 2.1 The Four-Part Plot Skeleton (P5 Upper Primary Arc)
Upper primary compositions require narrative momentum and psychological realism across four slots:
1. **Opening (Hook, Context & Baseline Atmosphere):** Establishes normal conditions, character relationships, and an underlying baseline emotional state before the disruption occurs.
2. **Build-up (Inciting Incident, Escalation & Causal Chains):** The problem arises. Crucially, events do not happen randomly; each event is caused by the previous reaction ($Event \to Emotional Reaction \to Choice \to Consequence \to New Event$). Stakes escalate.
3. **Turning Point / Climax (Crisis, Internal Dilemma & Costly Action):** The critical crossroads. The character faces a genuine dilemma where doing the right thing involves sacrifice, risk, or loss. The choice reveals true character.
4. **Resolution (Believable Fallout & Organic Reflection):** Aftermath and settlement. The character experiences an internal shift based on what occurred, avoiding pre-packaged moral aphorisms (*"Honesty is the best policy"*).

### 2.2 P5–P6 High-Value Narrative Levers

#### A. Internal Conflict & Dilemmas (Beyond P3/P4 "Feelings")
In lower primary, feeling sad or happy was sufficient. In Upper Primary, characters must experience **competing motivations**:
- *Protagonist Dilemma:* Wants to protect a friend's secret VS. Fears becoming an accomplice to theft.
- *Cost of Choice:* Doing the right thing must carry a real cost (e.g., detention, social embarrassment, losing a competition). If doing the right thing is easy, there is no narrative drama.

#### B. Multiple Perspectives and Empathy
Stories become two-dimensional when supporting characters exist merely to be talked to. P5 writing requires understanding the other person's interiority:
- *Supporting Character Depth (The Lily Principle):* Why is Lily hesitant? Is she afraid of being blamed? Does she feel betrayed?
- *Contrasting Reactions:* When an accident happens, show how the victim feels versus how the guilty bystander reacts.

#### C. Building Tension & Narrative Deceleration (Pacing)
P3/P4 students often rush through the most important moment in two sentences (*"Suddenly, the glass broke. Then I confessed."*). Upper Primary writing requires **narrative deceleration**:
- Slowing down time at the critical moment.
- Zooming in on micro-actions: the trembling hand, the ticking clock, the deafening silence, the frozen breath.
- Heightening anticipation before an inevitable confrontation.

#### D. Selective FAST & Show Not Tell
- **Selective Application:** Reject the mechanical rule of *"one Feeling, one Action, one Speech, one Thought per paragraph"*. A tense silence often requires only an **Action + Thought**. A confrontation requires **Speech + visceral Feeling**.
- **Physical & Behavioral Evidence:** Convert abstract statements into physiological reactions (e.g., dry throat, clutching hem of shirt, avoiding eye contact).

#### E. Transition-Action-Detail (TAD) Pacing
- **Transition:** Temporal or spatial pivot (*"With five minutes left before the dismissal bell..."*).
- **Action:** The core event (*"...Marcus reached into the lost-and-found tray."*).
- **Detail:** Deepening through internal dialogue or sensory cues (*"...His fingers brushed against the metal watch, cold against his clammy skin."*).

### 2.3 Explicit Upper Primary Anti-Patterns
1. **The Instant Saint:** A protagonist who never feels tempted and immediately does the right thing without any internal struggle.
2. **The Moral Puppet:** A supporting character who exists solely to say: *"Remember what our teacher said! Stealing is wrong!"*
3. **The Weather Intro Filler:** Spending 50 words on chirping birds and golden sunbeams that have zero relevance to a classroom theft story.
4. **The Idiom Dump:** Shoving memorised idioms (*"a bolt from the blue," "as happy as a lark"*) into scenes where they sound artificial or overdramatic.
5. **The Preacher's Epilogue:** Ending with a generic cliché (*"I learnt that honesty is the best policy and I will never do it again"*) rather than a personal, character-specific realization.

---

## 3. Exact Data Schema

### 3.1 IndexedDB Architecture (`CompoHelperEnglishDB`, Version 2)

```mermaid
erDiagram
    STRATEGY_CARDS ||--o{ REVIEW_LOGS : "schedules"
    PHRASE_CARDS ||--o{ REVIEW_LOGS : "schedules"
    PROMPT_TEMPLATES ||--o{ SESSION_LOGS : "used in"

    STRATEGY_CARDS {
        string id PK "strat-001"
        string scaffolding_level "LEVEL_1_RECALL | LEVEL_2_GUIDED | LEVEL_3_INDEPENDENT | LEVEL_4_EVALUATE"
        string category "MOTIVATION_CONFLICT | TENSION_PACING | PERSPECTIVE_EMPATHY | FAST | 5W1H | SHOW_NOT_TELL | TAD | THEME_LINK | CRITIQUE_REVISION"
        string sub_category "Internal Dilemma | Pacing Deceleration | Empathy | Actions | Thoughts | Causality"
        string_array theme_tags "Honesty, Responsibility, Courage, Empathy, Peer Pressure"
        string title "Short descriptive exercise title"
        string scenario_prompt "The baseline scenario or flawed passage"
        string guiding_question "Specific challenge or critique prompt"
        string_array hints "Progressive hints (revealed 1 by 1)"
        string model_answer "Exemplary developed response / revision"
        string technique_breakdown "Pedagogical rationale explaining WHY this works"
        string anti_pattern_warning "Common trap or artificial formula to avoid"
        int srs_box "1 to 5 (Leitner)"
        float srs_interval "Interval in days"
        string due_date "ISO YYYY-MM-DD"
        string last_reviewed "ISO YYYY-MM-DD"
        int total_reviews "Total review attempts"
        int lapses "Demotion count"
    }

    PHRASE_CARDS {
        string id PK "phr-001"
        string phrase "Target phrase / sentence pattern"
        string meaning "Meaning and context of usage"
        string example_sentence "Sentence illustrating natural usage"
        string_array theme_tags "Dilemma, Tension, Relief, Guilt, Determination"
        string_array functional_tags "FAST:Thought, FAST:Action, Pacing:Slowdown, Transition"
        string_array suitable_slots "Opening, Build-up, Climax, Resolution"
        string anti_pattern "Mandatory warning: when NOT to use"
        int srs_box "1 to 5 (Leitner)"
        float srs_interval "Interval in days"
        string due_date "ISO YYYY-MM-DD"
        string last_reviewed "ISO YYYY-MM-DD"
        int total_reviews "Total review count"
        int lapses "Demotion count"
    }

    PROMPT_TEMPLATES {
        string id PK "prm-001"
        string title "Prompt title"
        string theme "Target exam theme (e.g. A Difficult Decision)"
        string prompt_type "Theme-Based | Picture-Based | Situational"
        string situation_context "Brief context description"
        string default_slot1 "Opening baseline context"
        string default_slot2 "Build-up causal escalation"
        string default_slot3 "Climax internal crisis & turning point"
        string default_slot4 "Resolution fallout & reflection"
        string pivotal_scene_prompt "Specific scene prompt for 5-min macro drill"
        string_array suggested_phrase_ids "References to PhraseCard IDs"
    }

    CONFIG {
        string key PK "settings singleton"
        string exam_date "Target exam date (YYYY-MM-DD)"
        int daily_review_limit "Max reviews per day (default: 10)"
        int daily_new_limit "Max new cards per day (default: 2)"
        float voice_rate "TTS speech rate (default: 0.9)"
        string voice_lang "Preferred TTS language (en-SG > en-GB > en-US)"
        boolean audio_enabled "Enable/disable Web Speech API"
        int total_xp "Cumulative learner experience points"
        int current_streak "Consecutive days practiced"
        string last_streak_date "ISO YYYY-MM-DD of last practice"
    }

    SESSION_LOGS {
        string date PK "ISO YYYY-MM-DD"
        int stage1_reviews_completed "Count of cards reviewed"
        int stage1_new_learned "Count of new cards introduced"
        int stage1_again_count "Count of Again ratings"
        int stage1_good_count "Count of Good ratings"
        int stage1_easy_count "Count of Easy ratings"
        string stage2_prompt_id "Prompt ID used for Macro-drill"
        string stage2_slot1_text "Student opening notes"
        string stage2_slot2_text "Student build-up notes"
        string stage2_slot3_text "Student climax notes"
        string stage2_slot4_text "Student resolution notes"
        string stage2_pivotal_scene_text "Drafted scene elaboration"
        int duration_seconds "Total practice time in seconds"
        boolean completed "True if both stages finished"
    }
```

### 3.2 Master Spreadsheet CSV Specification
Three distinct CSV formats are supported:

#### A. Strategy Cards CSV (`strategies.csv`)
Headers: `id,scaffolding_level,category,sub_category,theme_tags,title,scenario_prompt,guiding_question,hints,model_answer,technique_breakdown,anti_pattern_warning`
- Standard RFC-4180 format. Semicolons (`;`) delimit arrays in `theme_tags` and `hints`.

#### B. Phrase Bank CSV (`phrases.csv`)
Headers: `id,phrase,meaning,example_sentence,theme_tags,functional_tags,suitable_slots,anti_pattern`
- Semicolons (`;`) delimit arrays in `theme_tags`, `functional_tags`, and `suitable_slots`.

#### C. Macro Prompts CSV (`prompts.csv`)
Headers: `id,title,theme,prompt_type,situation_context,default_slot1,default_slot2,default_slot3,default_slot4,pivotal_scene_prompt,suggested_phrase_ids`

### 3.3 Concrete Upper Primary Sample Records

#### 1. Level 4 Evaluation & Critique ("Draft Doctor") Record (`StrategyCard`)
```json
{
  "id": "strat-eval-001",
  "scaffolding_level": "LEVEL_4_EVALUATE",
  "category": "CRITIQUE_REVISION",
  "sub_category": "Internal Dilemma vs. Instant Saint",
  "theme_tags": ["Doing the Right Thing", "Honesty"],
  "title": "Fixing the 'Instant Saint' Flaw in a Confession Scene",
  "scenario_prompt": "DRAFT TO CRITIQUE:\n'When Mrs Tan asked who broke the projector remote, Ryan felt very bad. He immediately stood up and said, \"Mrs Tan, it was an accident, I broke it.\" Mrs Tan praised him for being an honest boy who always does the right thing.'",
  "guiding_question": "Why is this draft unconvincing for Upper Primary? Identify the missing internal conflict, then write a revision showing what Ryan feared losing before he made the difficult choice.",
  "hints": [
    "Critique: Ryan acts like an 'instant saint'—there is zero hesitation or fear of punishment.",
    "Revision Step 1: Show his internal panic (what happens if he confesses? what happens if he stays quiet?).",
    "Revision Step 2: Show the physical delay before his courage takes over."
  ],
  "model_answer": "CRITIQUE:\nThe character shows no realistic fear or dilemma. Confession feels effortless, and the teacher's reaction is a generic moral sermon.\n\nPURPOSEFUL REVISION:\nMrs Tan’s sharp gaze swept across the silent classroom. A cold sweat prickled Ryan’s neck. If he spoke up, he would face detention and have to pay for the remote with his allowance. But if he kept quiet, the whole class would stay back after school. His heart hammered in his ears as his fingers twisted the hem of his uniform. Taking a ragged breath before fear could pin him to his chair, Ryan pushed himself up.",
  "technique_breakdown": "Upper Primary realism requires showing the cost of the decision. Ryan calculates the consequence (detention, allowance loss) and battles his fear before acting.",
  "anti_pattern_warning": "Do not turn teachers into instant praise-machines. Real consequences exist, and honest choices are hard.",
  "srs_box": 1,
  "srs_interval": 1.0,
  "due_date": "2026-11-15",
  "last_reviewed": null,
  "total_reviews": 0,
  "lapses": 0
}
```

#### 2. Level 2 Guided Application: Multiple Perspectives / The Lily Principle (`StrategyCard`)
```json
{
  "id": "strat-persp-001",
  "scaffolding_level": "LEVEL_2_GUIDED",
  "category": "PERSPECTIVE_EMPATHY",
  "sub_category": "Supporting Character Integrity",
  "theme_tags": ["Peer Pressure", "Doing the Right Thing"],
  "title": "Supporting Character: Giving Lily Her Own Stakes",
  "scenario_prompt": "Lily sees her best friend Chloe about to cheat during a weighted assessment by looking at notes hidden in her pencil case.",
  "guiding_question": "Do not make Lily a moral robot who preaches about school rules. Develop Lily's perspective: show her conflicting loyalties between protecting Chloe and stopping an unfair act.",
  "hints": [
    "What does Lily fear Chloe will think of her if she interferes?",
    "How does Lily physically communicate her warning without publicly exposing Chloe?",
    "Show Lily's internal hesitation before she taps Chloe's desk."
  ],
  "model_answer": "Lily froze, her pencil hovering above her test paper. Shouting for the invigilator would mean Chloe's immediate zero and the end of their five-year friendship. Yet sitting by while Chloe cheated felt like a punch to the gut. Swallowing the lump in her throat, Lily dropped her eraser so it bounced against Chloe’s shoe, locking eyes with her friend and shaking her head in frantic, silent pleading.",
  "technique_breakdown": "Lily possesses agency: she protects the friendship while actively intervening through a discreet physical action (dropping the eraser) rather than preaching.",
  "anti_pattern_warning": "Never have a supporting character say: 'Chloe, cheating is against the rules!' Children handle peer dilemmas with secrecy and emotional friction.",
  "srs_box": 1,
  "srs_interval": 1.0,
  "due_date": "2026-11-15",
  "last_reviewed": null,
  "total_reviews": 0,
  "lapses": 0
}
```

#### 3. Level 3 Independent Application: Pacing Deceleration at the Turning Point (`StrategyCard`)
```json
{
  "id": "strat-pacing-001",
  "scaffolding_level": "LEVEL_3_INDEPENDENT",
  "category": "TENSION_PACING",
  "sub_category": "Narrative Deceleration",
  "theme_tags": ["Tension", "Courage"],
  "title": "Slowing Down the Climax: The Knock on the Door",
  "scenario_prompt": "After accidentally shattering the staff room window with a soccer ball, Keith has walked up to the Vice-Principal's office to confess. He is standing outside the frosted glass door.",
  "guiding_question": "Do not rush inside. Slow down the narrative for 3 sentences: show the sensory atmosphere outside the door, Keith's physical hesitation, and the precise moment his hand contacts the wood.",
  "hints": [
    "(Independent Level: Formulate without hints first. Toggle if stuck.)"
  ],
  "model_answer": "The frosted glass door loomed before Keith, the black letters of 'VICE-PRINCIPAL' etched like an indictment. Down the corridor, the distant chime of the dismissal bell sounded like a lifeline he had just abandoned. His knuckles hovered an inch from the polished wood, his breath caught in his throat, before he forced his hand forward and rapped twice against the timber.",
  "technique_breakdown": "Narrative deceleration: expands 3 seconds into a full paragraph. Contrasts the escape option (distant bell) with the irreversible physical action (knocking).",
  "anti_pattern_warning": "Avoid rushing: 'I walked to the office, knocked, and went in.' The tension lives in the hesitation.",
  "srs_box": 1,
  "srs_interval": 1.0,
  "due_date": "2026-11-15",
  "last_reviewed": null,
  "total_reviews": 0,
  "lapses": 0
}
```

#### 4. Phrase Bank Record: P5 Tension & Internal Dilemma (`PhraseCard`)
```json
{
  "id": "phr-001",
  "phrase": "wrestled with his conscience",
  "meaning": "Experienced deep internal moral conflict between what was safe/easy and what was right.",
  "example_sentence": "Holding the stray twenty-dollar note in his pocket, Daniel wrestled with his conscience as he watched the elderly stallholder search frantically under the counter.",
  "theme_tags": ["Honesty", "Doing the Right Thing", "Integrity"],
  "functional_tags": ["FAST:Thought", "Internal Dilemma"],
  "suitable_slots": ["Build-up", "Turning Point / Climax"],
  "anti_pattern": "DO NOT use for trivial choices (e.g., whether to buy noodles or rice). DO NOT use if the character immediately acts without emotional pain.",
  "srs_box": 2,
  "srs_interval": 3.0,
  "due_date": "2026-11-16",
  "last_reviewed": "2026-11-13",
  "total_reviews": 2,
  "lapses": 0
}
```

---

## 4. UI Wireframe and User Experience

### 4.1 UI Design System & Upper Primary Aesthetic
- **Mature, Clean, Distraction-Free:** Modern typography, clear visual hierarchy, neutral slate theme with purposeful accent colors (emerald for success, amber for alerts, indigo for review modes).
- **Desktop & Android Ergonomics:** Full desktop keyboard shortcut system (`Space`, `1`, `2`, `3`, `H`) plus large touch targets ($\ge 48\text{px}$) for tablet/phone.
- **Scaffolding Indicator Pill:** Visual badge indicating whether the current card is `Level 1: Recall`, `Level 2: Guided`, `Level 3: Independent`, or `Level 4: Critique & Revise`.

### 4.2 Detailed Wireframes

#### A. Stage 1 Micro-Drill Interface (Showing Level 4 Critique Mode)
```
+-------------------------------------------------------------------------------+
| COMPO HELPER  [Card 4 of 10]  [Level 4: Critique & Revise]  [⏱ Elapsed: 03:15] |
| CATEGORY: [ Internal Dilemma ]                       THEME: [ Honesty/Courage]|
+-------------------------------------------------------------------------------+
|                                                                               |
|  DRAFT TO EVALUATE:                                                           |
|  "When Mrs Tan asked who broke the projector remote, Ryan felt very bad.      |
|   He immediately stood up and said, 'Mrs Tan, it was an accident, I broke it.'|
|   Mrs Tan praised him for being an honest boy who always does the right thing."|
|                                                                               |
|  CHALLENGE:                                                                   |
|  Why is this draft unconvincing for Upper Primary? What internal conflict     |
|  is missing? How would you rewrite Ryan's turning point to show real courage? |
|                                                                               |
|  [ 💡 Progressive Hint (1/3) ]             [ 🔊 Read Aloud (TTS) ]            |
|                                                                               |
|  YOUR THOUGHT / SCRATCHPAD (Oral formulation or quick bullet points):         |
|  [                                                                        ]   |
|                                                                               |
|                       [ ⎵ FLIP & REVEAL EVALUATION ]                          |
|                                                                               |
|============================= (REVEALED ON FLIP) ==============================|
|                                                                               |
|  CRITIQUE & DIAGNOSIS:                                                        |
|  • Flaw: "Instant Saint" reaction. Zero fear of consequences or hesitation.   |
|  • Flaw: Unrealistic teacher response (instant moral speech).                 |
|                                                                               |
|  PURPOSEFUL REVISION:                                                         |
|  "Mrs Tan’s sharp gaze swept across the silent classroom. A cold sweat        |
|   prickled Ryan’s neck. If he spoke up, he would face detention and pay for   |
|   the remote with his savings. But staying quiet meant the whole class would  |
|   be punished. His heart hammered as his fingers twisted the hem of his       |
|   uniform. Taking a ragged breath before fear could pin him to his chair,     |
|   Ryan pushed himself up."                                                    |
|                                                                               |
|  ⚠️ ANTI-PATTERN TO AVOID:                                                    |
|  Never make doing the right thing effortless. The character must risk loss.   |
|                                                                               |
+-------------------------------------------------------------------------------+
| HOW EFFECTIVE WAS YOUR RECALL & EVALUATION?                                   |
| [ 1. Again (1d) ]         [ 2. Good (3d) ]          [ 3. Easy (7d) ]          |
|  (Shortcut: 1)             (Shortcut: 2)             (Shortcut: 3)            |
+-------------------------------------------------------------------------------+
```

#### B. Stage 2 Macro-Drill Interface (Upper Primary Arc & Dilemma)
```
+-------------------------------------------------------------------------------+
| STAGE 2: 5-MIN MACRO-DRILL (THEME-TO-SCENE BUILDER)     [ ⏱ TIMER: 03:20 / 5:00] |
| THEME: "A Difficult Choice"  | PROMPT: Whispers in the Corridor               |
+-------------------------------------------------------------------------------+
| STEP 1: VERIFY 4-PART SKELETON (CAUSAL FLOW) (2 MINS)                         |
|                                                                               |
| [1. Opening]   : Normal recess. Chloe confides a secret mistake to Lily.      |
| [2. Build-up]  : Incident escalates; innocent student accused by discipline. |
| [3. Climax]    : Lily's Dilemma: Loyalty to Chloe VS Justice for classmate.   |
| [4. Resolution]: Private confrontation with Chloe; shared responsibility.    |
|                                                                               |
|-------------------------------------------------------------------------------|
| STEP 2: ELABORATE PIVOTAL TURNING POINT (3 MINS)                              |
| Challenge: Write the 3-4 sentence climax. Show Lily's internal dilemma, the   |
| physical signs of tension, and her decisive action.                           |
|                                                                               |
| Levers: [✔ Internal Conflict]  [✔ Pacing Deceleration]  [✔ Selective FAST]    |
| Mastered Phrases: [ wrestled with his conscience ] [ lump in his throat ]     |
|                                                                               |
| [ Draft your pivotal scene here...                                          ] |
| [                                                                           ] |
| [                                                                           ] |
|                                                                               |
|                     [ ✔ COMPLETE 15-MINUTE ROUTINE ]                          |
+-------------------------------------------------------------------------------+
```

---

## 5. Daily Session State Flow

### 5.1 15-Minute Daily Schedule Protocol
1. **0:00 – 0:30 (Daily Queue Assembly):**
   - Query cards where `due_date <= today`.
   - Max 10 reviews + 2 new cards. Prioritised by lowest Leitner Box, highest `lapses`.
   - Scaffolding distribution dynamically balances recall, guided application, and critique.
2. **0:30 – 10:00 (Stage 1 Micro-Drills):**
   - Learner engages with 8–10 strategy cards across the 4 scaffolding tiers.
   - Learner formulates oral or short scratchpad notes.
   - Hints fade progressively: Level 3 cards have hints collapsed by default.
   - Learner flips card, inspects Critique / Model Answer / Breakdown, and self-grades (`Again`, `Good`, `Easy`).
3. **10:00 – 10:30 (Stage 2 Transition):**
   - Random prompt loaded from Upper Primary Prompt bank.
   - 5-minute timer engages with audio warning at 1 min remaining.
4. **10:30 – 15:00 (Stage 2 Macro-Drill):**
   - Learner reviews the 4-part skeleton for causal integrity ($A \to B \to C$).
   - Learner focuses writing on the **Pivotal Turning Point / Dilemma**.
   - Learner applies selective FAST and tension deceleration.
5. **15:00 (Lockout & Consolidation):**
   - Session written to `SESSION_LOGS`.
   - Consolidation screen engages: *"15 minutes complete. Memory consolidation occurs during rest. See you tomorrow!"*

---

## 6. Spaced Repetition Algorithm

### 6.1 Modified Leitner 5-Box Engine with Exam Date Clamping
- **Box 1:** 1-day interval (Immediate review).
- **Box 2:** 3-day interval (Short-term reinforcement).
- **Box 3:** 7-day interval (Weekly anchor).
- **Box 4:** 14-day interval (Bi-weekly retrieval).
- **Box 5:** 30-day interval (Long-term mastery).

### 6.3 Deterministic Queue Capping & Daily Quota Guard
To prevent infinite queue replenishment loops (the "always 2 active cards" defect):
1. **Daily Session Check:** If `session_logs[today]?.completed === true`, `buildDailyQueue()` returns `[]` (0 cards due). The dashboard displays *"Today's Mission Complete! 🎉"*.
2. **New-Card Quota Guard:**
   $$\text{Introduced Today} = \text{Count}(\text{cards with } \text{last\_reviewed} == \text{today} \text{ and } \text{total\_reviews} == 1)$$
   $$\text{Remaining New Allowance} = \max(0, \text{daily\_new\_limit} - \text{Introduced Today})$$
   New unreviewed cards (`total_reviews === 0`) are only appended if $\text{Remaining New Allowance} > 0$.
3. **Cards Reviewed Today Exclusion:** Any card where `last_reviewed === today` is excluded from today's `dueCards` so completed cards are never recycled into the same day's queue.
4. **Day 1 Onboarding Batch:** When 0 total reviews exist across the deck, an initial 6-card cohort is scheduled to ensure the first daily routine has full substance.

### 6.4 Gamification Engine (XP, Ranks & Daily Streaks)
- **XP Earning:**
  - Micro-drill review (Level 1–3): +10 XP
  - Micro-drill review (Level 4 Critique): +15 XP
  - Macro-drill pivotal turning point elaborated: +50 XP
  - Daily session completion bonus: +50 XP
  - Streak bonus: $+5 \text{ XP} \times \min(\text{streak\_days}, 7)$
- **Upper Primary Writer Ranks:**
  - Level 1: 🥉 *Apprentice Scribe* (0 – 249 XP)
  - Level 2: 🥈 *Word Crafter* (250 – 599 XP)
  - Level 3: 🥇 *Scene Builder* (600 – 1,199 XP)
  - Level 4: 💎 *Plot Architect* (1,200 – 2,399 XP)
  - Level 5: 👑 *Master Storyteller* (2,400+ XP)
- **Habit Streak (🔥):** Increments on consecutive days based on `last_streak_date`; resets to 1 if a day is missed. Displayed persistently in header and dashboard.

---

## 7. Seed Content Strategy (Upper Primary Transition & Expansion Pack 1)

The database contains **24 Strategy Cards, 24 Phrase Cards, and 6 Macro Prompts**, covering essential Upper Primary (P5 transition) writing competencies without diluting quality.

### 7.1 Strategy Cards Breakdown (24 Total Cards)
#### Baseline Seed Cohort (Cards 1–12):
1. **EVAL-01 (Level 4):** Fixing the "Instant Saint" flaw in a confession scene (Ryan and projector).
2. **EVAL-02 (Level 4):** Fixing the "Moral Puppet" flaw in a supporting character (Lily's dialogue).
3. **EVAL-03 (Level 4):** Fixing the "Idiom Dump" in an emotional scene (replacing forced idioms with physical detail).
4. **PERSP-01 (Level 2):** Supporting Character Agency: Giving Lily her own stakes during a cheating dilemma.
5. **PERSP-02 (Level 2):** Empathy & Contrasting Perspectives: The accidental bully vs. the humiliated peer.
6. **PACING-01 (Level 3):** Narrative Deceleration: The 5 seconds before knocking on the Vice-Principal's door.
7. **PACING-02 (Level 3):** Escalating Build-up: Moving from an innocent lie to an uncontrollable rumour.
8. **MOTIV-01 (Level 2):** Competing Wants: The desire to win a prize vs. the knowledge that a teammate cheated.
9. **THEME-01 (Level 3):** Costly Action in "Doing the Right Thing": Sacrificing personal gain for another's dignity.
10. **TAD-01 (Level 2):** P5 TAD Transition: Smoothly shifting from classroom dismissal to an empty, tense corridor.
11. **SHOW-01 (Level 2):** Showing Internal Panic without emotional labels (trembling hands, shallow breath).
12. **5W1H-01 (Level 1):** Causal Linkage: Explaining WHY an apology was rejected instead of magically resolving the plot.

#### Foundation Expansion Pack 1 (Cards 13–24):
13. **EVAL-04 (Level 4):** Fixing the "Instant Forgiveness" Miracle Resolution (broken Lego spaceship restitution).
14. **EVAL-05 (Level 4):** Purging the "Weather Report" Introduction (replacing sunny clichés with conflict stakes).
15. **EVAL-06 (Level 4):** Replacing Teacher Monologues with Realistic Authority (Mr Lim's firm silence).
16. **PERSP-03 (Level 2):** Supporting Character Agency: The Reluctant Accomplice (Lucas at the doorway).
17. **PERSP-04 (Level 2):** Empathy Across Friction: The Crushed Runner (contrasting victory with defeat).
18. **PACING-03 (Level 3):** Narrative Deceleration: The Unopened Envelope (stretching 5 seconds of tension).
19. **PACING-04 (Level 3):** Causal Escalation: A Whispered Rumour Spreads (mutating gossip across the day).
20. **MOTIV-02 (Level 2):** Internal Battle: Duty vs. Instant Gratification (finishing poster vs. video game mall trip).
21. **THEME-02 (Level 3):** Costly Amends: Surrendering the Prize (Gavin returning the trophy for borrowed lines).
22. **TAD-02 (Level 2):** TAD: Confronting a Friend by the Lockers (cutting against the departure crowd).
23. **SHOW-02 (Level 2):** Showing Guilt Through Physical Avoidance (dinner table body language).
24. **5W1H-02 (Level 1):** 5W1H: The Deeper Why Behind an Academic Lie (filial guilt vs. fear of punishment).

### 7.2 Phrase Bank Breakdown (24 Upper Primary Phrases)
1. *"wrestled with his conscience"* (Theme: Dilemma | FAST: Thought)
2. *"a cold sweat prickled his neck"* (Theme: Fear/Guilt | FAST: Feeling)
3. *"an agonizing silence descended"* (Theme: Tension | Sensory: Sound)
4. *"rooted to the spot by conflicting loyalties"* (Theme: Dilemma | FAST: Action)
5. *"his fingers hovered inches from..."* (Theme: Hesitation | FAST: Action)
6. *"weighed heavily upon her mind"* (Theme: Responsibility | FAST: Thought)
7. *"summoned every ounce of courage"* (Theme: Courage | FAST: Action)
8. *"swallowed the bitter lump in his throat"* (Theme: Remorse | FAST: Feeling)
9. *"locked eyes in frantic, silent pleading"* (Theme: Peer Conflict | FAST: Action)
10. *"let out a ragged breath"* (Theme: Relief/Tension | FAST: Action)
11. *"a pang of remorse tightened in his chest"* (Theme: Guilt | FAST: Feeling)
12. *"steeled himself against the inevitable consequence"* (Theme: Resolution | FAST: Thought)
13. *"a heavy, suffocating guilt gnawed at him"* (Theme: Guilt | FAST: Feeling)
14. *"words caught in her throat"* (Theme: Hesitation / Remorse | FAST: Speech)
15. *"the color drained from his face"* (Theme: Shock / Fear | FAST: Action)
16. *"his heart sank like a stone"* (Theme: Disappointment / Dread | FAST: Feeling)
17. *"a flicker of hesitation flashed across her eyes"* (Theme: Dilemma | FAST: Action)
18. *"steeled his resolve and took a step forward"* (Theme: Courage | FAST: Action)
19. *"the ticking of the wall clock sounded deafening"* (Theme: Tension / Deceleration | Sensory: Sound)
20. *"lowered his gaze, unable to bear the scrutiny"* (Theme: Shame / Confession | FAST: Action)
21. *"a bitter wave of regret washed over him"* (Theme: Regret | FAST: Feeling)
22. *"the temptation whispered in the back of his mind"* (Theme: Internal Dilemma | FAST: Thought)
23. *"forced a tremulous smile to mask her panic"* (Theme: Concealing Emotion | FAST: Action)
24. *"the classroom held its collective breath"* (Theme: Climax Tension | Sensory: Atmosphere)

### 7.3 Macro Prompts Breakdown (6 Prompts Total)
1. **Prompt 1:** *A Difficult Decision* (Theme: Doing the Right Thing). Witnessing a friend cheat during an exam.
2. **Prompt 2:** *The Weight of a Secret* (Theme: Responsibility). Covering up a damaged school laptop.
3. **Prompt 3:** *Speaking Up* (Theme: Moral Courage). Defending an unpopular student falsely accused.
4. **Prompt 4:** *An Unintended Consequence* (Theme: Honesty). A harmless prank that goes out of hand.
5. **Prompt 5:** *A Broken Promise* (Theme: Responsibility & Integrity). Neglecting a shared poster for online gaming.
6. **Prompt 6:** *Standing in Someone Else's Shoes* (Theme: Empathy & Inclusion). Resisting clique mockery to welcome a transfer peer.

### 7.4 Non-Destructive Content Synchronization (`syncSeedsNonDestructive`)
When new seed content packs are deployed, existing user progress (Leitner boxes, review intervals, lapses, XP, and streaks) is preserved with zero data loss:
- The engine fetches all existing keys via `getAllKeys()` in a single read transaction.
- Only missing IDs are appended to `IndexedDB` as unlearned cards (`srs_box: 1, total_reviews: 0, due_date: today`).
- Existing cards and user configurations are never overwritten or reset.

---

## 8. Technical Architecture and Compatibility

### 8.1 Single-File Execution vs. Service Worker Sandboxing
- The application core is a standalone, single-file HTML document (`index.html`) using native `IndexedDB`.
- Modern browsers reject Service Worker registration over the `file://` protocol. Therefore, the app core operates 100% independently without requiring a Service Worker.
- Service Worker registration is guarded:
  ```javascript
  if (location.protocol.startsWith('http') && 'serviceWorker' in navigator) {
    navigator.serviceWorker.register('sw.js').catch(() => {});
  }
  ```
  This allows desktop and Android users to run the file directly from storage or from a simple local server without console exceptions.

### 8.2 Cross-Device Synchronization Protocol
- `IndexedDB` is sandboxed to individual devices.
- The 1-click **"Export Backup (JSON)"** and **"Import Backup (JSON)"** workflow enables immediate cross-device transfers between Windows PC and Android tablets via Google Drive, WhatsApp, or local network.

### 8.3 Web Speech API Audio Fallback
- Targets `en-SG` with fallbacks to `en-GB`, `en-US`, and generic `en`.
- If system audio is missing on Android, the app fails gracefully and operates in silent visual mode.

---

## 9. Explicit Non-Goals (Scope Circuit Breakers)

1. **NO LLM / Cloud AI Text Generation:** No API calls to external language models. Active recall must come from the student.
2. **NO Free-Text Automated NLP Grading:** Self-evaluation against structural rubrics builds stronger self-regulation at Upper Primary.
3. **NO User Accounts, Logins, or Cloud Databases:** All state lives locally on the device in `IndexedDB`.
4. **NO Full-Length 400-Word Essay Typing:** Prevents typing fatigue in a 15-minute routine.
5. **NO Voice Dictation / Speech Recognition:** Prevents spelling and punctuation degradation.

---

## 10. Atomic Implementation Plan

```mermaid
flowchart TD
    S1[Step 1: Core IndexedDB & Default Seed Engine] --> S2[Step 2: RFC-4180 CSV & JSON Backup Subsystem]
    S2 --> S3[Step 3: Leitner 5-Box Spaced Repetition Engine]
    S3 --> S4[Step 4: UI Shell, CSS System & Audio Synthesis]
    S4 --> S5[Step 5: Stage 1 Micro-Drill Interface with 4 Scaffolding Tiers]
    S5 --> S6[Step 6: Stage 2 Macro-Drill Interface with Dilemma Builder]
    S6 --> S7[Step 7: Parent Content Management & History Views]
    S7 --> S8[Step 8: End-to-End Verification & Standalone Packaging]
```

- **Step 1:** Native transactional `IndexedDB` wrapper (`CompoHelperEnglishDB`) with initial seed dataset.
- **Step 2:** RFC-4180 CSV parser/serializer and 1-click JSON backup/restore.
- **Step 3:** Deterministic Leitner 5-box scheduling engine with exam clamping and daily queue limits.
- **Step 4:** Responsive CSS3 design system (touch targets $\ge 48\text{px}$) and Web Speech API helper.
- **Step 5:** Stage 1 Micro-Drill component supporting Level 1 to Level 4 (Recall, Guided, Independent, Critique).
- **Step 6:** Stage 2 Macro-Drill component featuring 4-part skeleton, pivotal dilemma builder, and 5-min timer.
- **Step 7:** Content manager modal, card editor table, and session history logging.
- **Step 8:** Cross-browser verification on Windows Edge/Chrome and Android mobile browser.

---

## 11. Technical and Pedagogical Risks & Mitigations

| Risk | Category | Impact | Mitigation Strategy |
| :--- | :--- | :--- | :--- |
| **Mechanical "FAST Dumping"** | Pedagogical | High | Student tries to force all 4 FAST elements into every sentence. **Mitigation:** Anti-pattern alerts emphasize selective choice (e.g. *"Pick ONLY 1 or 2 levers"*). |
| **"Lily as Moral Puppet"** | Pedagogical | High | Supporting characters exist solely to preach morals. **Mitigation:** Level 2 & 4 exercises specifically drill supporting character agency, fear, and competing stakes. |
| **Premature "Easy" Self-Grading** | Pedagogical | Medium | Student overestimates quality of oral recall. **Mitigation:** Rubric breakdown explicitly lists criteria (e.g. *"Did you show internal conflict and consequence?"*) before grading buttons appear. |
| **Android Speech Synthesis Silence** | Technical | Low | Android device lacks installed English TTS voice. **Mitigation:** Safe try/catch wrapper; full visual text remains on screen. |
| **Accidental Mobile Cache Clear** | Technical | High | OS battery or storage cleanup wipes `IndexedDB`. **Mitigation:** Prominent dashboard reminder when > 7 days elapse without a JSON backup. |
| **CSV Encoding Errors (Excel)** | Technical | Medium | Excel saving CSV in ANSI/Windows-1252. **Mitigation:** UTF-8 BOM detection and row-level validation with explicit error dialogs. |

---

*Halt Condition: Blueprint updated and complete. Halting execution. Awaiting user review and formal approval before proceeding to Phase 3 (Implementation).*


---

## 12. Version 2.2.0 Upgrade Specification — Active Transfer & Closed-Loop Bridge

> **Status:** Phase 2 Blueprint Addendum (Awaiting User Approval)  
> **Target Fixes:** Eliminate passive self-grading, activate Phrase SRS, cover the 18-mark Language pillar, enforce blank 3-picture planning, and ingest personalized error packs from `compo-tutor`.

### 12.1 Summary of Architectural & Pedagogical Upgrades
1. **Unified 7+3 Daily SRS Queue (`SRS.buildDailyQueue` Fix):**
   - Daily review limit remains **10 items max**, dynamically composed of **up to 7 Strategy/Grammar cards + up to 3 Phrase-in-Context cards** (backfilling from the other store if one pool has fewer items due).
   - Cards imported from `compo-tutor` (`is_personal === true` or `id.startsWith("ct_")`) sort ahead of generic unreviewed Box-1 seeds so real essay blind spots are drilled first.
   - Phrase cards reviewed in Stage 1 update their own `srs_box`, `srs_interval`, `due_date`, `last_reviewed`, `total_reviews`, and `lapses` in the `phrases` object store.
2. **Stage 1 Anti-Passivity Scratchpad Gate (`>= 8 Words`):**
   - For `LEVEL_3_INDEPENDENT`, `LEVEL_4_EVALUATE`, and `PHRASE` cards, **Flip & Reveal** (`Space` / button) remains locked until the student types **at least 8 words** in `#s1-scratchpad` (live word badge `X / 8 words min`).
   - Phrase cards in Stage 1 display the target `phrase`, `meaning`, `suitable_slots`, and `anti_pattern`, challenging the student to write 1 original P5 sentence deploying the phrase naturally; flipping reveals `example_sentence`.
   - Configurable in `CONFIG` (`enforce_typing_gate: true` default) with a toggle in the Data/Settings view.
3. **8-Card P5 `LANGUAGE_MECHANICS` Seed Pack (`LANG-01` – `LANG-08`):**
   - Added non-destructively via `syncSeedsNonDestructive()` (expanding seed strategies from 24 to **32 cards**):
     - `LANG-01` (`LEVEL_4_EVALUATE`): Action-Scene Tense Shift Trap (past-to-present slips mid-climax).
     - `LANG-02` (`LEVEL_4_EVALUATE`): Past Perfect Flashback Anchoring (`had broken` vs `broke`).
     - `LANG-03` (`LEVEL_4_EVALUATE`): Dialogue Punctuation & Lowercase Speech Tags.
     - `LANG-04` (`LEVEL_4_EVALUATE`): Comma-Splice & Run-On Surgery in High-Tension Scenes.
     - `LANG-05` (`LEVEL_2_GUIDED`): Subject-Verb Agreement Across Prepositional Distractors.
     - `LANG-06` (`LEVEL_3_INDEPENDENT`): Participial Openers Without Dangling Subject Mismatch.
     - `LANG-07` (`LEVEL_4_EVALUATE`): Reported Speech Tense Backshift.
     - `LANG-08` (`LEVEL_3_INDEPENDENT`): Narrative Transitions vs. Stiff Essay Connectors.
4. **Alternating 5-Minute Stage 2 (`PLAN_SPRINT` vs. `CLIMAX_SPRINT`) & True 3-Picture Prompts:**
   - **Schema Upgrade on `PROMPT_TEMPLATES`:** Every prompt includes `pictures: [{ id, label, detail }, ...]` (3 MOE-style picture cards) while preserving `default_slot1..4` as hidden sample reference plans.
   - **Phrase Chip Bugfix:** Stage 2 loads phrases matching `prompt.suggested_phrase_ids` (falling back to theme-matched phrases) instead of `allPhrases.slice(0, 6)`.
   - **Strict 15-Minute Routine Preserved via Day A / Day B Alternation** (tracked via `config.last_stage2_mode` + manual override toggle pill):
     - **Day A — `PLAN_SPRINT` (5:00 Timer — 3-Picture Blank Planning):**
       1. Displays **Topic Title + 3 Selectable Picture Cards** (no plot spoiler paragraph).
       2. Student selects **1 or 2 pictures** and picks a **Causal Role** for each (`Triggers Problem` | `Escalates Conflict` | `Drives Climax Choice`).
       3. All 4 skeleton boxes (`s2-slot1..4`) start **blank**.
       4. **Completion Gate (`+100 XP`):** Requires `>= 1` picture with a causal role + **all 4 skeleton slots `>= 4 words` each**. Unlocks collapsible *"Compare with Sample Plan"* (`default_slot1..4`) and saves `config.pending_student_plan` for the next session's Climax Sprint.
     - **Day B — `CLIMAX_SPRINT` (5:00 Timer — Turning-Point Scene Elaboration):**
       1. Loads `config.pending_student_plan` from Day A (or prompt's reference skeleton if none exists) as a compact read-only plan card at top.
       2. Displays `prompt.suggested_phrase_ids` chips and climax challenge.
       3. **Completion Gate (`+100 XP`):** Requires `#s2-scene-draft` to contain **`>= 25 words`** before `Complete Routine` unlocks; clears `pending_student_plan` upon completion.
5. **1-Click `CompoDrillPackV1` Importer (`📥 Import Compo-Tutor Drill Pack`):**
   - Added to the Data & Content Manager view alongside existing CSV buttons (`strategies.csv`, `phrases.csv`, `prompts.csv` remain 100% supported).
   - Validates `packFormat === "compo-drill-pack"`, upserts `strategies` (`is_personal: true`, `srs_box: 1`, `due_date: today` for new IDs; preserves SRS state if re-imported unless lapsed) and `phrases`, and alerts exact import counts.

### 12.2 v2.2.0 Acceptance Criteria (`CH-AC-01` – `CH-AC-08`)
1. **CH-AC-01 (7+3 Unified SRS Queue):** `SRS.buildDailyQueue` returns at most `daily_review_limit` (10) items mixing due/new `strategies` (target 7) and `phrases` (target 3), prioritizing `is_personal` Box-1 cards first, and updates SRS fields on the correct store (`strategies` vs `phrases`) upon rating.
2. **CH-AC-02 (8-Word Typing Gate):** On `LEVEL_3_INDEPENDENT`, `LEVEL_4_EVALUATE`, and `PHRASE` cards (when `enforce_typing_gate !== false`), the Flip button and `Space` shortcut are disabled until scratchpad word count `>= 8`.
3. **CH-AC-03 (Language Mechanics Seeds):** `SEED_STRATEGIES` contains 32 cards including `LANG-01` through `LANG-08` under category `LANGUAGE_MECHANICS`, synced non-destructively into existing databases without wiping prior review history or streaks.
4. **CH-AC-04 (True 3-Picture Prompts & Suggested Phrases Fix):** All 6 seed prompts include 3 selectable `pictures` items (synced onto existing seed prompt records non-destructively), and Stage 2 renders `prompt.suggested_phrase_ids` rather than `slice(0, 6)`.
5. **CH-AC-05 (Day A `PLAN_SPRINT` Blank Skeleton & Role Gate):** In `PLAN_SPRINT` mode, `s2-slot1..4` initialize empty, student must lock `>= 1` picture causal role and type `>= 4` words in all 4 slots before `Complete Routine (+100 XP)` enables, and completing saves `pending_student_plan`.
6. **CH-AC-06 (Day B `CLIMAX_SPRINT` Continuity & 25-Word Gate):** In `CLIMAX_SPRINT` mode, `pending_student_plan` (if present) renders as the reference outline, and `Complete Routine (+100 XP)` stays disabled until `#s2-scene-draft` has `>= 25` words.
7. **CH-AC-07 (1-Click `compo-drill-pack.json` Import):** Uploading a valid `CompoDrillPackV1` JSON file upserts personal `strategies` and `phrases` cleanly without erasing existing cards, logs, XP, or streaks; invalid JSON rejects safely with a clear message.
8. **CH-AC-08 (Zero-Regression Single-File Integrity):** `compo-helper/index.html` remains a 100% standalone, zero-CDN single-file app with intact CSV import/export, JSON full backup/restore, Web Speech TTS, and bumped `sw.js` cache version.

### 12.3 Atomic Implementation Plan (`compo-helper` v2.2.0)
1. **`[M]` Seed & Schema Upgrade (`compo-helper/index.html`):** Add `LANG-01..08` strategy seeds, add `pictures[]` to `SEED_PROMPTS` (with non-destructive prompt field backfill so existing 2-week user data gets the 3 pictures without resetting progress!), and add `enforce_typing_gate` / `last_stage2_mode` / `pending_student_plan` defaults to `CONFIG`.
2. **`[M]` Unified 7+3 SRS & Stage 1 Typing Gate (`compo-helper/index.html`):** Upgrade `SRS.buildDailyQueue()`, render `PHRASE` cards in Stage 1, wire store-aware SRS saving, and enforce the live `>= 8` word scratchpad gate on L3/L4/Phrase cards.
3. **`[M]` Alternating Stage 2 (`PLAN_SPRINT` / `CLIMAX_SPRINT`) & Effort Gates (`compo-helper/index.html`):** Add 3-picture selector + causal-role dropdowns, blank skeleton initialization + sample-plan reveal, `suggested_phrase_ids` lookup fix, Day A -> Day B plan handoff, and completion word-count gates.
4. **`[S]` `CompoDrillPackV1` Importer & Cache Bump (`compo-helper/index.html`, `sw.js`):** Add `DB.importDrillPackJSON()` button & handler in the Data tab and bump `sw.js` cache version.

### 12.4 Additional Risks & Mitigations (v2.2.0)
| Risk | Category | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| **Overwriting Child's Existing 2-Week Streak/Boxes on Upgrade** | Technical | Critical | `syncSeedsNonDestructive()` MUST preserve all existing `strategies`, `phrases`, `session_logs`, `total_xp`, and `current_streak` in `CompoHelperEnglishDB`, only appending missing `LANG-01..08` IDs and patching missing `pictures[]` arrays onto `prm-001..006`. |
| **Small-Screen Typing Fatigue on 8-Word Gate** | UX | Medium | Threshold kept tight (`8 words` = 1 short sentence) with an explicit parent toggle (`Enforce 8-Word Scratchpad Gate`) in the Data/Settings panel. |


---

## 13. Version 2.6.0 Upgrade Specification — Live 5-Min Pre-Write Companion & Local 3-Pic Extractor

> **Status:** Phase 3 Implemented & Audited (`v2.6.0`) — `v2.5.1-stable` rollback snapshot preserved in `archive/v2.5.1/` and git tag `v2.5.1-stable`  
> **Phase 0 Triage:** **Medium+** (adds standalone Pre-Write Companion view, isolated IndexedDB `CompoHelperPlannerDB` v1 stores with client-side WebP compression, 4 additional copyright-safe seed prompts, SRS Phrase Loadout integration, and a local Python Paper-1 PDF extractor).

### 13.1 Overview
The **Live 5-Min Pre-Write Companion** (`📝 Plan` top-level view) eliminates "hit-and-miss" P5 Continuous Writing scores caused by zero pre-writing planning. Accessible directly before a child writes on physical foolscap paper (without gating behind Stage 1 SRS drills), it enforces a repeatable 3–5 minute exam-margin habit: load a 3-picture stimulus (via Android camera snap, 3 quick text labels, built-in copyright-safe prompts, or locally imported past-paper packs), lock a Picture-to-Theme causal verb, resolve a costly Dilemma Fork, jot 4 pencil-short plot bullets, and pin up to 3 Box 1–2 SRS phrases. Passing the strict 4-part habit gate unlocks a clean **1-Screen Writing Blueprint** with an optional 50-minute MOE exam pacing bar and 1-click Compo-Tutor clipboard export.

### 13.2 Tech Stack Decisions (Locked from Phase 1)
- **App Core:** Single-file vanilla HTML/CSS/JS in `index.html` + `sw.js` (network-first PWA, zero CDN, zero SaaS, Windows PC + Android Chrome compatible).
- **Local Persistence:** Keep `CompoHelperEnglishDB` permanently at **IndexedDB v2** untouched (`strategies`, `phrases`, `prompts`, `config`, `session_logs`) and isolate `prewrite_plans` and `paper_packs` inside a separate **`CompoHelperPlannerDB` v1** database so rolling back to `v2.5.1-stable` never throws an IndexedDB `VersionError`.
- **Client-Side Image Compression:** HTML5 `<canvas>` downscaling (`maxWidth: 1000px`, `image/webp` at `0.72` quality with `image/jpeg` fallback; target `<= 150 KB` per image) stored strictly in local IndexedDB.
- **Batch Past-Paper Extractor (PC Companion):** Standalone local Python 3 CLI (`tools/extract_3pic.py`) using FOSS `pymupdf` (`fitz`) + `Pillow` to crop user-downloaded Paper 1 PDFs into a private `CompoPaperPackV1` JSON file imported locally via `⚙️ Data`. `.gitignore` blocks `*.pdf` and `compo-paper-pack*.json` from public GitHub commits.

### 13.3 Data Schema

#### A. `CompoHelperPlannerDB` v1 Object Store: `prewrite_plans` (`keyPath: "id"`, index: `by_created_at`)
```json
{
  "id": "plan-20261202-173512",
  "created_at": "2026-12-02T17:35:12+08:00",
  "date": "2026-12-02",
  "source_type": "camera | labels | seed | paper_pack",
  "source_ref_id": "prm-007",
  "title": "Losing Something Precious",
  "image_data_url": "data:image/webp;base64,...",
  "pictures": [
    { "id": "pic1", "label": "Broken silver locket", "selected": true, "role": "triggers_problem" },
    { "id": "pic2", "label": "Crowded bus stop", "selected": false, "role": "" },
    { "id": "pic3", "label": "Lost & Found box", "selected": true, "role": "drives_climax" }
  ],
  "theme_proof_verb": "Return the locket despite wanting to keep the reward money",
  "dilemma_easy": "Pocket the locket silently and walk home",
  "dilemma_right": "Turn it in and wait for the crying owner",
  "dilemma_cost": "Miss the last bus and get scolded by Mum for being late",
  "beats": {
    "hook": "Rushing to bus stop after CCA, clutching new pocket money",
    "buildup": "Spot silver locket under bench; see younger girl searching in tears",
    "climax": "Bus arrives; torn between boarding on time vs running back to return it",
    "resolution": "Miss bus, face Mum's scolding, but pride replaces guilt"
  },
  "pinned_phrases": [
    { "id": "phr-001", "phrase": "torn between...", "target_beat": "Climax", "used": false }
  ],
  "planning_seconds": 245,
  "plot_doctor_warnings": []
}
```

#### B. `CompoHelperPlannerDB` v1 Object Store: `paper_packs` (`keyPath: "id"`, index: `by_source`) & `CompoPaperPackV1` JSON Import Format
```json
{
  "packFormat": "compo-paper-pack",
  "packVersion": "1.0",
  "generatedAt": "2026-12-02T23:00:00+08:00",
  "papers": [
    {
      "id": "pp-nanyang-2024-eoy",
      "school": "Nanyang Primary",
      "year": 2024,
      "exam": "P5 EOY Paper 1",
      "title": "Learning Something Important",
      "theme_hint": "Responsibility",
      "image_data_url": "data:image/webp;base64,...",
      "pictures": [
        { "id": "pic1", "label": "Picture 1" },
        { "id": "pic2", "label": "Picture 2" },
        { "id": "pic3", "label": "Picture 3" }
      ],
      "imported_at": "2026-12-02"
    }
  ]
}
```

#### C. `config` Store Extension (Non-Destructive Patch)
- `last_planner_xp_date: null` (`string | null`, local `YYYY-MM-DD`) — guards the optional `+25 XP` planner bonus to once per local day without ever modifying `current_streak`, `last_streak_date`, or `session_logs`.

#### D. Backup Compatibility (`schema_version: "2.6.0"`)
- `DB.exportBackupJSON()` exports `prewrite_plans` and `paper_packs` alongside the existing 5 stores.
- `DB.importBackupJSON()` restores `prewrite_plans` and `paper_packs` when present and cleanly defaults to empty arrays when importing older `2.1.0` backups.

### 13.4 Core Workflow & Deterministic Rules
1. **Top-Nav Entry (`📝 Plan`):** Opens `#view-planner` directly from anywhere (zero Stage 1 prerequisite) with a `05:00` soft planning stopwatch/countdown (warns at `01:00` and `00:30`, never blocks saving).
2. **Step 1 — Stimulus Intake (3 Tabs):**
   - **📷 Snap / Upload Paper:** `<input type="file" accept="image/*" capture="environment">` → client-side `<canvas>` compress to `<= 1000px` WebP (`<= 150 KB` target) + Title + 3 optional labels + check 1–2 pics + causal role (`Triggers Problem` | `Escalates Conflict` | `Drives Climax Choice`).
   - **✏️ 3 Quick Labels:** Title + 3 short picture labels + check 1–2 pics + causal role (zero image needed).
   - **📚 Prompt Bank & Local Papers:** Lists the 10 built-in copyright-safe prompts (`prm-001`–`prm-006` + 4 new seeds `prm-007`–`prm-010`: *Losing Something Precious*, *Kicking a Bad Habit*, *An Act of Courage*, *An Unforgettable Mistake*) plus any privately imported `paper_packs` (rendering their cropped 3-pic image).
3. **Step 2 — Theme Lock & Dilemma Fork:**
   - **Theme-Proof Action** (`>= 2 words`) + 6 one-tap P5 starter chips.
   - **Dilemma Fork:** `Easy/Selfish Choice` (`>= 2 words`), `Right/Brave Choice` (`>= 2 words`), `Real Cost / Risk` (`>= 3 words`).
4. **Step 3 — 4 Pencil-Short Micro-Bullets + Plot Doctor Warnings:**
   - Inputs: `Hook` (`>= 3 words`), `Build-up` (`>= 3 words`), `Slow-Mo Climax` (`>= 4 words`), `Resolution` (`>= 3 words`).
   - **Plot Doctor (Deterministic Regex/Rules — non-blocking amber alerts):**
     - Flags opening clichés (`bright and sunny`, `sunny morning`, `birds were chirping`, `alarm rang`, `woke up early`).
     - Flags ending clichés (`honesty is the best policy`, `learnt my lesson`, `learned my lesson`, `all a dream`, `never do it again`).
     - Flags overly verbose bullets (`> 22 words` in any single beat → *"Keep it pencil-short—save writing energy for foolscap."*).
5. **Step 4 — 3-Phrase SRS Ammo Loadout:**
   - Ranks `DB.getAll('phrases')` by theme/title keyword match and prioritizes `srs_box <= 2` (active learning pool); displays top 8 chips so the student can pin up to **3 phrases** tagged to a target beat (`Build-up` | `Climax` | `Resolution`).
6. **Strict 4-Part Gate → 1-Screen Writing Blueprint:**
   - **Lock Plan & Open Blueprint** enables ONLY when: (1) Title (`>= 2 chars`) + `>= 1` picture checked with causal role, (2) Theme-Proof Action `>= 2 words`, (3) Dilemma Fork (`>= 2` / `>= 2` / `>= 3` words), and (4) 4 Micro-Bullets (`>= 3` / `>= 3` / `>= 4` / `>= 3` words).
   - **1-Screen Blueprint View:** Compact high-contrast card (expandable 3-pic image thumbnail, Selected Pics + Roles, Dilemma Fork strip, 4 Beats, 3 Pinned SRS Phrases with check-off boxes while writing on paper).
   - **Optional 50-Min Exam Pacing Bar** (Start / Pause / Reset; off until tapped): visual timeline segmented into `Intro (5m)` → `Build-up (10m)` → `Climax (20m)` → `Resolution (5m)` → `Check & Edit (5m)` (45 min writing + 5 min planning = 50 min MOE Paper 1).
   - **Exports & History:** `📋 Copy for Compo-Tutor` (structured Markdown clipboard export), `💾 Download Plan JSON`, `📜 Past Plans` drawer with per-plan reload/delete and a 1-click `🧹 Strip Stored Photos (Keep Text Plans)` cleanup button to keep IndexedDB lean.

### 13.5 Acceptance Criteria (`PW-AC-01` – `PW-AC-10`)
1. **PW-AC-01 (Lossless Rollback & Isolated `CompoHelperPlannerDB` v1):** `CompoHelperEnglishDB` remains at version 2 untouched; `PlannerDB` initializes `CompoHelperPlannerDB` v1 (`prewrite_plans`, `paper_packs`) and `syncSeedsNonDestructive()` patches `last_planner_xp_date` in `config` while preserving 100% of existing `strategies`, `phrases`, `prompts`, `session_logs`, `total_xp`, and `current_streak` (zero `VersionError` if rolled back to `v2.5.1-stable`).
2. **PW-AC-02 (Zero-Gate Navigation):** Clicking `📝 Plan` in the top header opens `#view-planner` immediately regardless of whether Stage 1 SRS cards are due or completed.
3. **PW-AC-03 (All 3 Stimulus Modes & Client-Side Compression):** Uploading a large photo (> 1 MB) via Camera/File Snap compresses it via `<canvas>` to `<= 1000px` width WebP/JPEG (`<= 200 KB` data URL), and both `3 Quick Labels` and `Prompt Bank / Local Papers` populate selectable 3-pic checkboxes + causal role dropdowns.
4. **PW-AC-04 (Strict 4-Part Habit Gate):** `Lock Plan & Open Blueprint` remains `disabled` if any single gate requirement fails (missing title, 0 pics with role, theme verb `< 2` words, dilemma fields `< 2/2/3` words, or beats `< 3/3/4/3` words) and enables immediately once all 4 pass.
5. **PW-AC-05 (Deterministic Plot Doctor Alerts):** Typing `"It was a bright and sunny morning"` in Hook or `"I learnt my lesson"` in Resolution triggers specific amber warning messages without blocking Blueprint unlock; typing `> 22` words in a beat triggers the pencil-short warning.
6. **PW-AC-06 (SRS Ammo Loadout Integration):** Phrase suggestions query live `phrases` from IndexedDB, prioritize `srs_box <= 2` and theme matches, allow pinning up to 3 phrases with target beats, and render checkable boxes on the Blueprint.
7. **PW-AC-07 (1-Screen Blueprint, Optional Pacing Bar & Compo-Tutor Copy):** Locking a plan persists it to `prewrite_plans`, renders the Blueprint view, toggles the optional 45-min writing pacing bar cleanly (Start/Pause/Reset), and copies structured Markdown to clipboard via `📋 Copy for Compo-Tutor`.
8. **PW-AC-08 (SRS Streak Decoupling):** Locking a plan never mutates `current_streak`, `last_streak_date`, or `session_logs`; it awards `+25 XP` at most once per local calendar day (`last_planner_xp_date`).
9. **PW-AC-09 (Local Python PDF Extractor & Private Pack Import):** Running `python tools/extract_3pic.py --input-dir <dir> --output pack.json` on Paper 1 PDFs produces valid `CompoPaperPackV1` JSON with compressed WebP images (`<= 200 KB` each); importing it in `⚙️ Data → 📥 Import Local Paper Pack` upserts into `paper_packs` without touching existing data; invalid JSON rejects cleanly.
10. **PW-AC-10 (Backup Round-Trip & Storage Hygiene):** `DB.exportBackupJSON()` includes `prewrite_plans` and `paper_packs`; importing an older `2.1.0` backup succeeds without error; `Strip Stored Photos` removes `image_data_url` from saved plans while preserving text beats.

### 13.6 Explicit Non-Goals (Scope Circuit Breakers — v2.6.0)
- **No full essay drafting inside Compo Helper:** Actual composition writing remains on physical foolscap paper; marking/feedback remains in `compo-tutor`.
- **No AI / LLM API calls:** All Plot Doctor checks and phrase matching are 100% deterministic local JS rules (zero SaaS, works offline).
- **No automated scraping of `sgtestpaper.com`:** Users download PDFs manually; `tools/extract_3pic.py` operates strictly on local files, and `.gitignore` excludes `*.pdf` and `compo-paper-pack*.json`.
- **No coupling to daily SRS streak:** Skipping a live essay plan never breaks the 15-minute daily SRS streak.

### 13.7 Atomic Implementation Plan (Phase 3 Execution Order)
1. **`[M]` `PlannerDB` (`CompoHelperPlannerDB` v1), 4 Safe Prompt Seeds & Backup Compatibility (`index.html`):** Keep `DB.version = 2` untouched, add `PlannerDB` (`prewrite_plans` and `paper_packs` stores), append `prm-007`–`prm-010` via `syncSeedsNonDestructive()`, add `last_planner_xp_date` to `DEFAULT_CONFIG`, and update `exportBackupJSON()` / `importBackupJSON()` + `importPaperPackJSON()` in `⚙️ Data`. *Testable:* Reload existing DB → verify `CompoHelperEnglishDB` stays v2, `CompoHelperPlannerDB` v1 stores exist, and existing streak/XP/cards are intact.
2. **`[M]` Pre-Write Planner Wizard UI & Image Compressor (`index.html`):** Add `📝 Plan` header nav button, `#view-planner` layout (5-min soft timer, 3 stimulus tabs including `<canvas>` WebP compressor, Theme-Proof + Dilemma Fork, 4 Micro-Bullets + Plot Doctor rules, 3-Phrase SRS Ammo Loadout, and strict 4-part gate). *Testable:* Gate stays locked until all 4 parts pass; large image compresses `< 200 KB`; Plot Doctor triggers on clichés.
3. **`[M]` 1-Screen Blueprint, Optional Pacing Bar & Plan History (`index.html`):** Build Blueprint display (expandable image, beats, checkable pinned phrases, Start/Pause/Reset exam pacing bar, `Copy for Compo-Tutor`, JSON export, Past Plans drawer + `Strip Stored Photos`, once-daily `+25 XP` decoupled from streak). *Testable:* Save plan → reload page → re-open from Past Plans; verify `current_streak` and `session_logs` untouched.
4. **`[M]` Local Python 3-Pic Extractor & Repo Hygiene (`tools/extract_3pic.py`, `tools/README.md`, `.gitignore`):** Build CLI using `pymupdf` + `Pillow` (auto-detects Continuous Writing page + `--page` override + WebP compression + `CompoPaperPackV1` output) and add `.gitignore` rules for `*.pdf` and `compo-paper-pack*.json`. *Testable:* Run script on sample PDF / synthetic test PDF → validate JSON schema + import cleanly into Compo Helper `⚙️ Data`.
5. **`[S]` Version Bump, SW Cache & Phase 4 Verification (`index.html`, `sw.js`):** Bump `APP_VERSION` and `CACHE_NAME` to `v2.6.0`, run `node` syntax validation + Python CLI test + full `PW-AC-01`–`PW-AC-10` audit.

### 13.8 Risks & Mitigations
| Risk | Category | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| **Rollback to `v2.5.1-stable` fails due to DB version mismatch** | Technical | Critical | Keep `CompoHelperEnglishDB` permanently at v2; isolate planner stores in `CompoHelperPlannerDB` v1 and freeze `v2.5.1-stable` git tag + `archive/v2.5.1/`. |
| **Android photo bloat slows JSON backups / quota** | UX / Storage | Medium | Mandatory `<canvas>` downscale (`maxWidth: 1000`, WebP `0.72` / JPEG fallback, ~60–150 KB) + 1-click `Strip Stored Photos` utility. |
| **Scanned image-only PDFs fail text heuristic in `extract_3pic.py`** | Technical | Medium | Provide explicit `--page <N>` CLI override and clear warning listing skipped files needing `--page`. |
| **Accidental public commit of copyrighted school PDFs/packs** | Legal | High | Add `*.pdf`, `compo-paper-pack*.json`, and `tools/input/` to `.gitignore`; keep private packs strictly in device IndexedDB. |
| **App-crutch dependency in real exam hall** | Pedagogical | Medium | Plot Doctor warns on verbose bullets (`> 22 words`), keeping the workflow 1-to-1 with 3-minute pencil exam-margin notes. |

*Phase 3 Implementation & Phase 4 Verification completed for `v2.6.0`.*

---

### 13.9 Simplified 3-Step Story Planner & Worked Demo Case (`v2.7.0`)
- **3-Step Guided Wizard (`#view-planner`):** Replaced the single-page 16-control wall-of-form with a progressive 3-step wizard (`1. Pictures` → `2. Tough Choice` → `3. Story Steps`), compact Recap Strip on Steps 2–3, inline step validation hints next to `← Back` / `Next Step →`, and plain-English kid labels.
- **Touch-Friendly Picture Cards:** Tapping a picture card selects/deselects it (max 2) and reveals 3 touchable role pills (`Starts the problem` → `triggers_problem`, `Makes it worse` → `escalates_conflict`, `Big turning point` → `drives_climax`), replacing the disabled `<select>` dropdowns.
- **Merged Step 2 Field:** Merged `Theme-Proof Action` and `Brave / Right Choice` into a single `💪 Brave Action (Proves the Topic)` input (`#pl-theme-verb`), syncing both `theme_proof_verb` and `dilemma_right` in saved `prewrite_plans` records and `Compo-Tutor` exports for 100% backward compatibility.
- **Collapsed Optional Tools:** Tucked the 3-phrase picker inside an expandable `<details>` toggle on Step 3 (without `[B1]` jargon) and collapsed the optional 45-minute writing pacing bar on the Blueprint view until tapped.
- **Maha Bodhi 2025 Interactive Demo (`"Making an improvement"`):** Added `👀 Maha Bodhi Demo` / `👀 See Example` CTA that populates all 3 steps with a complete worked example, per-step coaching tips, and a non-destructive Blueprint preview (`is_demo: true`, never persisted to `prewrite_plans` or mutating daily XP). Uses the locally imported Maha Bodhi paper scan (`pp-p5-english-eoy-2025-mahabodhi-compo`) when present in `CompoHelperPlannerDB.paper_packs`, and falls back to a copyright-safe 3-card text description otherwise.


---

## 14. Version 2.9.0 Upgrade Specification — Foolproof Local Paper Studio & In-App Paper Manager

> **Status:** Phase 3 Implemented & Audited (`v2.9.0`)  
> **Phase 0 Triage:** **Medium+** (adds localhost Paper Studio UI reusing existing `.venv` libraries + in-app cheat sheet and CRUD manager for `paper_packs` in `index.html`).

### 14.1 Overview
Replaces flag-driven CLI extraction (`--file`, `--page`, `--force`) with a zero-memorization visual workflow designed for infrequent monthly use. Double-clicking `tools/run_extract.bat` auto-extracts any new PDFs in `tools/input/` and opens **CompoHelper Paper Studio** (`http://127.0.0.1:8866`) in the browser, displaying every extracted 3-picture prompt visually with 1-click `p1..pN` page-thumbnail switching, inline title/school/year editing, and single-paper deletion before saving into the cumulative `tools/output/compo-paper-pack.json`. Inside Compo Helper's **⚙️ Data** tab, a collapsible **4-Step Cheat Sheet** and **Manage Imported Local Papers** list let the user remember the workflow months later and preview, rename, or delete imported papers directly on both PC and Android tablet.

### 14.2 Tech Stack Decisions (Locked from Phase 1)
- **Paper Studio Backend (`tools/paper_studio.py`):** 100% Python standard library (`http.server.ThreadingHTTPServer`, `urllib.parse`, `webbrowser`, `json`, `threading`) + existing `.venv` FOSS packages (`pymupdf` + `pillow`), reusing `extract_3pic.py`'s exact scoring, margin-trimming, and WebP compression functions. Zero new `pip` installs.
- **Port & Network Isolation:** Strictly bound to `127.0.0.1` (default port `8866` to avoid conflicting with `back-up-hub` on `8764`, auto-falling back to an OS-assigned free port if occupied).
- **Compo Helper Frontend (`index.html`):** Single-file vanilla HTML/CSS/JS; operates directly on `CompoHelperPlannerDB.paper_packs` (`v1`, keeping `CompoHelperEnglishDB` untouched at `v2`).
- **Cumulative Output & Privacy Invariants:** Continues writing to the single gitignored cumulative `tools/output/compo-paper-pack.json` (1-file PC → tablet sync); PDFs remain in `tools/input/` and are auto-skipped once extracted.

### 14.3 Local Paper Studio API & Data Contract (`tools/paper_studio.py`)

#### A. Endpoints (Loopback `127.0.0.1` Only)
| Method & Path | Purpose | Request / Response |
|---|---|---|
| `GET /` | Serves embedded single-page Paper Studio UI | `text/html` (dark-slate theme matching Compo Helper) |
| `GET /api/state` | Lists all extracted papers in `compo-paper-pack.json` + any skipped/pending PDFs in `tools/input/` + source PDF availability (`page_count`) | `{ outputPath, inputDir, papers: [...], pending: [{ filename, reason, pageCount }] }` |
| `GET /api/pdf-thumb?file=<name>&page=<1..N>` | Renders a lightweight JPEG/WebP thumbnail (`width <= 320px`) of page `N` of a PDF in `tools/input/` (or fallback `tools/input/done/`) | `image/webp` bytes (path strictly confined to `tools/input` tree) |
| `POST /api/extract-new` | Runs cumulative auto-extraction on newly dropped PDFs in `tools/input/` (skips already-extracted IDs) | `{ added, kept, skipped, state }` |
| `POST /api/set-page` | Extracts/re-extracts page `page` (1-based) of `filename` (with optional `cropMode`: `auto` \| `full`), upserts into `compo-paper-pack.json` | Body: `{ filename, page, cropMode? }` → `{ ok, paper, state }` |
| `POST /api/update-meta` | Edits `title`, `school`, `year`, `exam` of an existing paper ID inside `compo-paper-pack.json` | Body: `{ id, title, school, year, exam? }` → `{ ok, paper }` |
| `POST /api/delete-paper` | Removes paper `id` from `compo-paper-pack.json` (does not delete the source `.pdf` on disk) | Body: `{ id }` → `{ ok, removedId }` |
| `POST /api/shutdown` | Cleanly shuts down the local Paper Studio server | `{ ok: true }` |

#### B. Compo Helper `⚙️ Data` Tab Additions (`index.html`)
- **4-Step Cheat Sheet (`<details id="data-paper-guide">`):** Embedded right inside the `📦 Private 3-Pic Past Paper Pack` card explaining: (1) Drop PDFs in `tools\input\`, (2) Double-click `tools\run_extract.bat` to verify/fix visually, (3) Click **📥 Import Local Paper Pack (.json)** on PC, (4) Sync that single `.json` file to tablet via Quick Share/Drive/Telegram and tap **📥 Import Local Paper Pack** there *(never Restore Full Backup)*.
- **Manage Imported Local Papers (`<details id="data-paper-manager">`):** Lists all records from `PlannerDB.getAll('paper_packs')` sorted newest-first / by school, with per-paper actions:
  - **🔍 View** (opens existing `#modal-img-lightbox`)
  - **✏️ Rename** (inline edit for `title`, `school`, `year` saved via `PlannerDB.put('paper_packs', updated)`)
  - **🗑️ Delete** (confirmation prompt → `PlannerDB.delete('paper_packs', id)` → refreshes `#data-paper-pack-count` and Planner dropdown)

### 14.4 Acceptance Criteria (`PS-AC-01` – `PS-AC-08`)
1. **PS-AC-01 (1-Click Launch & Auto-Extract):** Double-clicking `tools/run_extract.bat` with no arguments starts `tools/paper_studio.py` on `127.0.0.1`, auto-extracts any new PDFs in `tools/input/` without overwriting existing entries in `tools/output/compo-paper-pack.json`, and opens the browser UI; passing CLI flags (e.g. `--file`, `--page`) preserves direct CLI mode.
2. **PS-AC-02 (Visual Skipped-PDF Recovery):** Any skipped/pure-scan PDF appears in a highlighted **Needs Page Selection** section with clickable `p1..pN` page thumbnails; clicking a page extracts it (`<= 180 KB` WebP), upserts into `compo-paper-pack.json`, and moves it into the Verified Papers grid.
3. **PS-AC-03 (1-Click Wrong-Page Fix):** Clicking **📄 Change Page** on any verified paper (whose source PDF exists in `tools/input/` or `tools/input/done/`) displays its `p1..pN` thumbnails; clicking the correct page replaces that ID in place inside `compo-paper-pack.json` without creating duplicates.
4. **PS-AC-04 (Studio Metadata Edit & Delete):** Editing a paper's `title`/`school`/`year` or clicking **🗑️ Delete** persists immediately to `tools/output/compo-paper-pack.json` while leaving source `.pdf` files untouched and preserving all other papers.
5. **PS-AC-05 (Path Traversal & Loopback Security):** `/api/pdf-thumb` and `/api/set-page` reject filenames escaping `tools/input/` (e.g. `../index.html`) with HTTP `400/403`, and the server binds exclusively to `127.0.0.1`.
6. **PS-AC-06 (In-App 4-Step Cheat Sheet):** Opening **⚙️ Data** in `index.html` displays the collapsible 4-Step Cheat Sheet inside the Private Paper Pack card (including the warning not to use Full Backup Restore for syncing papers).
7. **PS-AC-07 (In-App Paper Manager CRUD):** Expanding **📋 Manage Imported Local Papers** in **⚙️ Data** lists all local `paper_packs` with working **🔍 View** (lightbox), **✏️ Rename** (persists to `CompoHelperPlannerDB`), and **🗑️ Delete** (removes from `CompoHelperPlannerDB` and updates the count badge).
8. **PS-AC-08 (Zero-Regression Compatibility):** `CompoHelperEnglishDB` remains at `v2`, `CompoHelperPlannerDB` remains at `v1`, `compo-paper-pack.json` keeps exact `CompoPaperPackV1` format, and `.gitignore` continues excluding `*.pdf` and `compo-paper-pack*.json`.

### 14.5 Explicit Non-Goals (What We Deliberately Will NOT Build)
- **No cloud upload or third-party sync service:** All PDFs and extracted packs remain strictly local on your PC and device IndexedDB (zero SaaS, zero copyright redistribution).
- **No OCR engine installation (e.g. Tesseract):** Clicking the right page thumbnail in Paper Studio is faster and more reliable than installing/maintaining local OCR binaries.
- **No splitting 1-by-1 into separate JSON files:** Keeps a single cumulative `tools/output/compo-paper-pack.json` for 1-file tablet sync.
- **No automatic splitting of Picture 1 / 2 / 3 into 3 separate crops:** Keeps the full Continuous Writing prompt sheet as one crisp zoomable WebP.

### 14.6 Atomic Implementation Plan (Phase 3 Execution Order)
1. **`[M]` Refactor Reusable Helpers & Build `tools/paper_studio.py`:** Expose clean importable helpers in `tools/extract_3pic.py` (pack load/save + single-PDF page render) and implement `tools/paper_studio.py` (`ThreadingHTTPServer` on `127.0.0.1:8866`, endpoints in 14.3A, embedded single-page UI with visual grid, `p1..pN` clickable thumbnails, inline metadata edit, delete, and Shutdown button). *Testable:* Start server in test script → call `/api/state`, `/api/pdf-thumb`, `/api/set-page`, `/api/update-meta`, `/api/delete-paper`, traversal guard (`../`), and `/api/shutdown`.
2. **`[S]` Update `tools/run_extract.bat` & `tools/README.md`:** Make double-click (no args) launch `tools/paper_studio.py` while preserving CLI flag / drag-and-drop fallback (fixing the `(...)` parenthesis batch quirk too). *Testable:* `py_compile` + verify bat routing logic.
3. **`[M]` Add In-App Cheat Sheet & Paper Manager to `index.html` (`v2.9.0`) + Bump `sw.js`:** Add collapsible 4-Step Cheat Sheet and Manage Imported Local Papers list (View/Rename/Delete) inside `⚙️ Data`, bump `APP_VERSION` and `CACHE_NAME` to `v2.9.0`. *Testable:* Node VM syntax + invariant checks (`DB` v2, `PlannerDB` v1, CRUD methods).
4. **`[S]` Phase 4 Verification & Push:** Run full `PS-AC-01`–`PS-AC-08` verification (including live Paper Studio API tests against existing PDFs in `tools/input/`), verify clean `git status`, commit, and push.

### 14.7 Risks & Mitigations
| Risk | Category | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| **Port `8866` already in use** | Technical | Low | Catch `OSError` and auto-bind to port `0` (OS-assigned ephemeral loopback port) before opening `webbrowser`. |
| **Thumbnail generation lag for 10+ multi-page PDFs** | UX | Medium | Lazy-load `/api/pdf-thumb` on demand (only fetch `p1..pN` thumbnails when a PDF is in **Needs Attention** or when the user clicks **📄 Change Page**), keeping initial page load instant. |
| **User forgets to close terminal window after Paper Studio** | UX | Low | Provide a prominent **🛑 Done / Close Studio** button in the web UI that calls `POST /api/shutdown` and cleanly exits the Python process. |
| **Accidental deletion of wrong paper** | UX | Low | Studio **Delete** only removes the JSON entry (source PDF stays untouched in `tools/input/`); **Scan for New PDFs** can re-extract anytime. |

*Phase 3 Implementation & Phase 4 Verification completed for `v2.9.0`.*
