# Intake Checklist

Ask only what the raw files and repo don't already answer. Ask everything in one message.

## Every project
1. What was the original assignment asking for? (Or drop the assignment sheet in the raw folder.)
2. Who is this for, and is that a real person/business or a class scenario? (Matters for honesty in the interview.)
3. What does it do, step by step, from the user's side?
4. Which tools, platforms, models, and data did you use?
5. Solo or team? If team, what exactly was your part?
6. Is there a public link (repo, demo, share link) that still works today? Any usage limits (credits, free tier)?
7. When did you finish it (month)?
8. Screenshots: what do you have, and can you capture the one that best proves it works?
9. **In my words** (always ask): why would a business care; what was the hardest part; how you solved it; what you learned; what you'd do differently.

## Chatbot (Chatbase)
- Names of every knowledge source file, and where each came from.
- Your custom instructions (paste or screenshot). Did they separate official rules from strategy opinions?
- Conversation starters and welcome message, as published.
- A question it answered well, a follow-up it handled, and a question it correctly said it didn't know (screenshot each).
- Help page link. Plan type and remaining message credits.

## n8n agents
- One page or two (see registry note)? Which agent is stronger?
- What starts each workflow (trigger), and what's the final output?
- Nodes used, any AI model or agent node, any external apps (Gmail, Sheets, Slack, APIs).
- Export the workflow JSON and a canvas screenshot of each.
- A real run: input and output (screenshot of an execution).
- Does it run on a schedule or by hand? Is it still active?

## LangChain agent
- What question or task does the agent handle? What tools does it call?
- Model and provider; where it ran (notebook, script, Colab); repo or notebook link.
- One example run: input, tool calls, final answer.
- Where it failed or hallucinated, and what you changed.
- API keys: confirm none are in the repo or notebook before linking it.

## Google AI Studio media project
- What media did you make (images, video, audio, text)? Which model or feature?
- Prompts you used, and how many tries to get a good result.
- The final outputs (files) and a screenshot of the AI Studio workspace.
- What the media is for (ad, explainer, product, class scenario).
- Any limits you hit (safety filters, quality, consistency between images).

## Machine learning (scikit-learn)
- Dataset: name, source, size (rows, columns), target variable.
- Problem type (classification or regression) and the business question.
- Cleaning and features: what you dropped, encoded, or created.
- Models tried and the final model. Metrics on the test set (accuracy, precision/recall, R squared, etc.) with real numbers.
- Notebook or repo link; a chart (confusion matrix, feature importance, predictions vs actual).
- What the numbers mean for a business decision.

## Django apps (Learning Log, Pickleball)
- Repo link and live link (already known: see the seeded intake).
- Which parts followed the course step by step, and which parts you designed yourself.
- For Pickleball: how you used Claude Code (specs, CLAUDE.md, plan mode) and which logic you can explain line by line.
- Screenshots: home, the main working screen, one detail screen, mobile view.
