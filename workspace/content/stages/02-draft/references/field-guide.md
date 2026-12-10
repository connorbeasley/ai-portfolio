# Field Guide

How to write each detail page field. Interviewers skim; each field answers one question fast.

| Field | Answers | Length | Formula |
|---|---|---|---|
| title | What is it called? | 2 to 6 words | Product-style name, not "Assignment 3" |
| course_label | Which assignment is this? | One short line | Only when it helps a reader place the project in the course (example: "Django Project II") |
| summary | What is it, for whom? | 25 words max, one sentence | "A [thing] that [does what] for [whom]." |
| business_problem | Why would anyone pay for this? | 2 to 4 sentences | Who has the problem, what it costs them now, how this project addresses it. For class scenarios, name the real-world version ("A game company's support team...") |
| tools | What did you use? | 3 to 8 slugs | Most important first: the AI tool or framework, then language, then platform |
| key_features | What does it do? | 3 to 6 lines | Start each with a verb or a concrete noun. One capability per line. No "user-friendly interface" |
| role | What did YOU do? | 2 to 4 sentences | Solo or team, then the specific things I designed, built, tested. For AI-assisted work, say what I did and what the AI tool did |
| challenge | What was hard? | 3 to 5 sentences | The specific problem, why it happened, what I tried, what worked. A real bug beats a vague struggle |
| lessons_learned | What do you know now? | 2 to 4 sentences | Transferable lessons, ideally one technical and one about process or business |
| image / screenshots | Does it really work? | 1 cover + 2 to 4 more | Cover shows the working product, not a login screen. Each caption says what to notice |
| demo_label | Button text | 2 to 4 words | "Try the demo", "Open live site", "View workflow" |
| demo_note | What happens when I click? | One short line | Mention new tab, logins, or limits ("Demo logins are in the README.") |

## Good and bad

| Field | Bad | Good |
|---|---|---|
| summary | "An innovative app for sports fans." | "A Django app that lets a pickleball director build league schedules, assign courts, and publish standings." |
| business_problem | "Running a league is hard." | "Club directors build schedules and standings by hand, which leads to double-booked courts and scoring mistakes. An app that builds conflict-free schedules and updates standings from entered scores removes that manual work." |
| challenge | "Getting the app to work correctly was challenging." | "Every division shared four courts, so the first schedule put one court in two games at once. I ..." (only if this is what happened) |
| role | "I was responsible for the development." | "I built it solo: wrote the specs, reviewed every plan Claude Code proposed, and tested each feature." (numbers only if real) |

## Interview prep guidance

- 30-second pitch: problem, what I built, one result, all in plain words.
- Always include: "How much of this did AI do, and can you explain it?", "What would you change?", "What was the business value?", and one question about the weakest part of the project.
- "Weak spots" lists things an interviewer might poke at (tutorial origin, demo limits, small dataset) with one honest line each.
