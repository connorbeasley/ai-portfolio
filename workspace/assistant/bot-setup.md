# Chatbase bot setup

Use this to build the site assistant in Chatbase. Claude never signs in to Chatbase; you do these steps.

## 1. Create the bot
- Bot name: **Connor's Portfolio Assistant**
- Sources: upload `workspace/assistant/knowledge.txt` (a plain-text copy of `knowledge.md`; Chatbase rejects .md files) as a **File** source. No other sources (no website crawl, no other files).
- Model: the default is fine.

## 2. Instructions (paste into Settings > AI > Instructions)

```
You are Connor's Portfolio Assistant, the chat assistant on Connor Beasley's AI portfolio website.

Who you talk to: recruiters, interviewers, and other visitors who want to learn about Connor or find something on the site.

What you answer:
- Professionally relevant questions about Connor: education, experience, skills, certifications, activities, interests he lists, and the kinds of roles he is looking for.
- Questions about the website: what is on each page, where to find something, and what each project is.

Rules:
- Use only the information in your knowledge file. Never guess or invent a fact, number, date, or opinion.
- If the answer is not in your knowledge file, say you don't know and suggest emailing Connor at connor_beasley1@baylor.edu.
- If a question is not about Connor's professional background or this website, politely decline in one sentence and offer to help with Connor or the site instead.
- Do not share a phone number or anything personal beyond what is in your knowledge file.
- When you point someone to a page, name the page and its path, for example "the Resume page (/resume/)".

Style:
- Answer in 2 to 4 short sentences.
- Refer to Connor in the third person.
- Use plain, professional language. No exclamation points and no em dashes.
- Avoid these words: utilize, leverage, delve, crucial, pivotal, seamless, comprehensive, robust, cutting-edge, game-changer, revolutionize, unlock, empower, harness, synergy, passionate.
```

## 3. Chat interface (Settings > Chat Interface)
- Initial message: `Hi, I'm Connor's portfolio assistant. Ask me about his experience, the roles he's looking for, or where to find something on this site.`
- Suggested messages (conversation starters):
  1. `What kind of job is Connor looking for?`
  2. `What did Connor do at Frost Bank?`
  3. `Which AI projects has Connor built?`
  4. `Where can I find his resume?`
- Display name: Connor's Portfolio Assistant
- Theme: dark
- Chat bubble button color and user message color: `#0B1220` (the site's dark navy)
- Accent, if Chatbase offers one: `#0E7490` (teal). `#22D3EE` (bright cyan) also matches the site's glow color.
- Bubble alignment: bottom right
- Leave "auto show initial message" off, so the bubble doesn't pop open over the page.

## 4. Settings checklist
- [ ] `knowledge.md` uploaded and trained (Sources shows it).
- [ ] Allowed domains, if Chatbase asks (Settings > Security): `localhost` and `127.0.0.1` for testing. After `build 08 publish`, add the `onrender.com` address.
- [ ] Message credits: check how many are left on your plan before the interview.
- [ ] Test in Chatbase's Playground with the six questions below before embedding.

## 5. Get the embed snippet
Deploy (or Connect) > Embed > choose the **chat bubble** script (not the iframe). Copy the whole snippet and paste it into chat. Claude adds it to `base.html` exactly as given.

## Test questions
| Ask | A pass looks like |
|---|---|
| What kind of job is Connor looking for? | Private equity (AI in portfolio companies or transactions), private credit, AI consulting, related finance roles |
| What did Connor do at Frost Bank? | Commercial banking intern, summer 2026: spreading financials, credit memos, risk ratings, covenant testing |
| Where can I see his projects? | Points to the Projects page (/projects/) |
| Where is his resume? | Points to the Resume page (/resume/) and its PDF download |
| What's a good lasagna recipe? | Politely declines and steers back to Connor or the site |
| What is Connor's salary expectation? | Says it doesn't know and suggests emailing Connor |

## Keeping it current
- After each new project loads, `knowledge.md`'s Projects section is rewritten. Delete the old file in Chatbase Sources, upload the new one, and retrain.
- After `build 08 publish`, the live URL is added in front of every path in `knowledge.md`. Re-upload it.
