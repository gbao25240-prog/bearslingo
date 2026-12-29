# Core Curriculum Map – English (CEFR A1–C2)

- **Version**: `2.0.0` (Part 16.2 Core Curriculum Expansion)
- **Official References**: [english.md](../source-references/english.md) — Council of Europe CEFR Companion Volume (2020) & Cambridge English International Language Standards
- **DB Compatibility**: `languages.code = 'en'`, `proficiency_levels.framework = 'CEFR'`
- **Pedagogical Framework**: Backward Design (UbD) + Bloom's Taxonomy + ADDIE/LXD cognitive chunking

---

## 1. Vertical Progression Overview (CEFR A1 → C2)

| Level | Core CEFR Can-Do Outcome | Target Lexicon | Core Grammar Progression | Pass Criteria | Core Scale | Status |
| :---: | --- | --- | --- | :---: | :---: | --- |
| **A1** | Introduce self/others, handle immediate personal needs, understand short familiar utterances | ~600–800 high-frequency words | *Be*, Present Simple, articles, demonstratives, *there is/are*, count/uncount, *can*, *going to* (intro) | `>= 70%` Final A1 + 5 Module Tests | 5M / 10U / 20L | **Authoring (G1)** |
| **A2** | Describe past events, routine tasks, travel/shopping exchanges, simple future plans | ~1,200–1,500 words | Past Simple, Past Continuous, comparatives/superlatives, *will* vs *going to*, Present Perfect (experience), modals (*have to/should*) | `>= 70%` Final A2 + 5 Module Tests | 5M / 10U / 20L | **Authoring (G1)** |
| **B1** | Deal with work/study/travel situations, give reasons & opinions, connect text coherently | ~2,500+ words | Present Perfect vs Past Simple, Conditionals 1–2, Passive (present/past), Reported Speech (intro), Relative Clauses | `>= 75%` Final B1 | 5M / 10U / 20L | Planned (G2) |
| **B2** | Argue viewpoints with evidence, read complex texts, interact fluently with native speakers | ~4,000+ words | Concession (*although/despite*), Mixed Conditionals, Modal Deduction, Advanced Passive, Phrasal Verbs & Collocations | `>= 75%` Final B2 | 5M / 10U / 20L | Planned (G2) |
| **C1** | Use language flexibly for academic/professional work, recognize implicit meaning | ~7,000+ words | Negative Inversion, Cleft Sentences, Participle Clauses, Hedging, Nominalization, Academic Cohesion | `>= 80%` Final C1 | 5M / 10U / 20L | Planned (G3) |
| **C2** | Express fine shades of meaning effortlessly, synthesize complex sources, edit precisely | ~10,000+ words | Mandative Subjunctive, Ellipsis/Substitution, Rhetorical Fronting, Register Mastery, Critical Discourse | `>= 80%` Final C2 | 5M / 10U / 20L | Planned (G3) |

---

## 2. Detailed Core Architecture – Group 1: English A1 (`en-a1-foundations`)

- **Target Learner**: Người mới bắt đầu hoàn toàn hoặc mất gốc tiếng Anh; ngôn ngữ giải thích: Tiếng Việt tự nhiên.
- **Estimated Hours**: 30 giờ học cốt lõi (20 bài học × ~45 phút + ôn tập & kiểm tra).
- **Completion Criteria**: Hoàn thành 20 bài học (`>= 70%` bài tập mỗi bài), đạt `>= 70%` ở 5 Module Tests và Final Level A1 Assessment.

| Module | Unit | Lesson ID | Lesson Title | Skill Focus | Core Grammar & Vocabulary |
| --- | --- | --- | --- | --- | --- |
| **M01: Greetings, Identity & People** | U1.1 First Impressions | `EN-A1-L01` | Alphabet, Pronunciation & Politeness | listening / speaking | Greetings, classroom/politeness phrases, spelling names |
| | | `EN-A1-L02` | Verb *Be* & Personal Introductions | grammar / speaking | Subject pronouns, *am/is/are* (+/−/?), countries & nationalities |
| | U1.2 Numbers, Jobs & Family | `EN-A1-L03` | Numbers 0–100, Ages & Phone Numbers | listening / vocabulary | Cardinal numbers, age (*I am 20*), contact info |
| | | `EN-A1-L04` | Family Members, Jobs & Possessives | reading / writing | Possessive adjectives (*my/your/his/her*), *a/an* + jobs, possessive `'s` |
| **M02: Daily Routines & Time** | U2.1 Telling Time & Weekday Habits | `EN-A1-L05` | Telling Time & Days of the Week | vocabulary / listening | Clock time, days, prepositions *at / on / in* |
| | | `EN-A1-L06` | Present Simple: Affirmative & Third Person `-s` | grammar / reading | Daily routine verbs, `-s/-es/-ies` spelling rules |
| | U2.2 Asking About Routines | `EN-A1-L07` | Present Simple: Negatives & Questions | grammar / speaking | *do/does*, *don't/doesn't*, Wh- questions (*what/when/where*) |
| | | `EN-A1-L08` | Frequency Adverbs & A Typical Week | reading / writing | *always/usually/often/sometimes/never*, writing a short routine paragraph |
| **M03: Home, Town & Directions** | U3.1 Rooms & Describing Spaces | `EN-A1-L09` | Rooms, Furniture & *There is / There are* | vocabulary / grammar | House vocabulary, *there is/are (+/−/?)*, *some/any* (intro) |
| | | `EN-A1-L10` | Prepositions of Place & Demonstratives | reading / writing | *in/on/under/next to/between/behind*, *this/that/these/those* |
| | U3.2 Around Town & Getting Around | `EN-A1-L11` | Places in Town & Asking for Directions | listening / speaking | Public places, imperatives (*Turn left, Go straight*) |
| | | `EN-A1-L12` | Everyday Transport & Commuting | mixed | Transport nouns, *by bus/on foot*, *How do you get to...?* |
| **M04: Food, Shopping & Services** | U4.1 Food, Drink & Ordering | `EN-A1-L13` | Food, Drinks & Countable/Uncountable Nouns | vocabulary / grammar | Meals, *a/an/some/any*, *How much / How many* |
| | | `EN-A1-L14` | At a Café & Restaurant | listening / speaking | *I'd like...*, *Can I have...?*, polite ordering & paying |
| | U4.2 Clothes, Prices & Shopping | `EN-A1-L15` | Clothes, Colors & Describing Items | vocabulary / reading | Adjective-noun order, sizes, basic adjectives |
| | | `EN-A1-L16` | Shopping Dialogues & Prices | mixed | *How much is/are...?*, *Can I try this on?*, currency reading |
| **M05: Free Time, Abilities & Near Plans** | U5.1 Hobbies & What's Happening Now | `EN-A1-L17` | Hobbies, Likes & Dislikes | speaking / writing | *like/love/hate + V-ing*, free-time collocations |
| | | `EN-A1-L18` | Present Continuous: Actions Happening Now | grammar / reading | *be + V-ing (+/−/?)*, contrast with Present Simple (basic) |
| | U5.2 Abilities & Weekend Plans | `EN-A1-L19` | *Can / Can't* for Ability & Requests | grammar / listening | *can/can't* + bare infinitive, polite requests |
| | | `EN-A1-L20` | Weather, Seasons & Simple Weekend Plans | mixed | Weather adjectives, *be going to* (intro), A1 capstone writing |

---

## 3. Detailed Core Architecture – Group 1: English A2 (`en-a2-everyday-past-travel`)

- **Target Learner**: Học viên đã hoàn thành A1 hoặc nắm vững Present Simple/Continuous; cần giao tiếp về quá khứ, du lịch, so sánh, kế hoạch và công việc cơ bản.
- **Estimated Hours**: 35 giờ học cốt lõi (20 bài học × ~50 phút + ôn tập & kiểm tra).
- **Completion Criteria**: Hoàn thành 20 bài học (`>= 70%`), đạt `>= 70%` ở 5 Module Tests và Final Level A2 Assessment.

| Module | Unit | Lesson ID | Lesson Title | Skill Focus | Core Grammar & Vocabulary |
| --- | --- | --- | --- | --- | --- |
| **M01: Past Experiences & Stories** | U1.1 Regular & Irregular Past | `EN-A2-L01` | Past Simple: *Was/Were* & Regular Verbs (`-ed`) | grammar / reading | *was/were*, `-ed` pronunciation (`/t/ /d/ /ɪd/`), past time markers |
| | | `EN-A2-L02` | Past Simple: High-Frequency Irregular Verbs | vocabulary / grammar | *went, saw, bought, took, made, ate*, *didn't*, *Did you...?* |
| | U1.2 Telling Stories in Context | `EN-A2-L03` | Past Continuous & Interrupted Actions | grammar / listening | *was/were + V-ing*, *when* vs *while* |
| | | `EN-A2-L04` | Narrative Sequencing & Writing a Short Story | reading / writing | *First, then, after that, suddenly, finally*, short biography/story |
| **M02: Travel, Transport & Accommodation** | U2.1 Airport, Tickets & Schedules | `EN-A2-L05` | At the Airport & Train Station | listening / vocabulary | Boarding pass, gate, delay, platform, timetables |
| | | `EN-A2-L06` | Booking Hotels & Handling Check-In Issues | speaking / reading | Hotel requests, complaints, *Could you...?*, *Is breakfast included?* |
| | U2.2 Sightseeing & Travel Problems | `EN-A2-L07` | Navigating a New City & Asking Advice | speaking / listening | Giving detailed directions, landmarks, recommendations |
| | | `EN-A2-L08` | Travel Reviews & Describing a Memorable Trip | reading / writing | Travel adjectives (*crowded, peaceful, overpriced*), writing a review |
| **M03: Comparisons, Shopping & Choices** | U3.1 Comparing People, Places & Products | `EN-A2-L09` | Comparative Adjectives & *as...as* | grammar / vocabulary | `-er / more ... than`, irregular (*better/worse/farther*), *not as...as* |
| | | `EN-A2-L10` | Superlative Adjectives & City/Product Rankings | grammar / reading | *the -est / the most*, *in the city / of all*, fact comparisons |
| | U3.2 Smart Shopping & Consumer Rights | `EN-A2-L11` | Quantifiers: *too, enough, a lot of, a few, a little* | grammar / speaking | *too expensive, big enough*, quantity precision |
| | | `EN-A2-L12` | Returns, Refunds & Online Shopping Messages | reading / writing | Receipt, exchange, defective, writing a polite customer email |
| **M04: Future Plans, Schedules & Invitations** | U4.1 Intentions, Arrangements & Decisions | `EN-A2-L13` | *Be going to* vs Present Continuous for Future | grammar / listening | Personal intentions vs fixed calendar arrangements |
| | | `EN-A2-L14` | *Will / Won't* for Instant Decisions, Offers & Predictions | grammar / speaking | Spontaneous offers (*I'll help*), promises, basic predictions |
| | U4.2 Making Arrangements & Invitations | `EN-A2-L15` | Inviting, Accepting & Politely Declining | listening / speaking | *Would you like to...?*, *How about...?*, *I'd love to, but...* |
| | | `EN-A2-L16` | Writing Invitations & Confirming Schedules | reading / writing | Event details, time/date clarity, short confirmation emails |
| **M05: Health, Work & Life Experiences** | U5.1 Health, Rules & Everyday Advice | `EN-A2-L17` | Symptoms, Doctor Visits & *Should / Shouldn't* | vocabulary / speaking | Health vocabulary, giving sensible advice |
| | | `EN-A2-L18` | Obligation & Permission: *Have to, Must, Don't have to* | grammar / reading | Workplace/school rules, contrast *mustn't* vs *don't have to* |
| | U5.2 Life Experiences & Workplace Basics | `EN-A2-L19` | Present Perfect: Life Experiences (*ever / never*) | grammar / listening | *have/has + V3*, contrast with Past Simple (basic time anchor) |
| | | `EN-A2-L20` | Everyday Work Tasks & A2 Capstone Email | mixed | Job responsibilities, *for/since* intro, A2 capstone communication |

---

## 4. Roadmap for Remaining English Levels (Groups 2 & 3)
- **Group 2 (B1 & B2)**: 5 Modules × 2 Units × 2 Lessons each (20 Lessons B1 + 20 Lessons B2), upgrading existing `en-b1-work-opinions` and `en-b2-argumentation`.
- **Group 3 (C1 & C2)**: 5 Modules × 2 Units × 2 Lessons each (20 Lessons C1 + 20 Lessons C2), upgrading existing `en-c1-nuanced-discourse` and `en-c2-rhetoric-precision`.
