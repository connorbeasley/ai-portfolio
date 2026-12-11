# Intake: langchain-agent
Status: complete
Registry id: 3
Last updated: 2026-12-10

## Source inventory
| File | What it is | Use for |
|---|---|---|
| `raw/langchain-agent/simple_chatbot_1.py` | My one-question chatbot, copied from `C:\Users\conno\Documents\LangChain\langchain_project_1` (the professor's `langchain_project_1` repo with my work added, Oct 27) | Facts, code |
| `raw/langchain-agent/simple_chatbot_2.py` | My interactive chat version (saved without `.py` in my folder). Fixed Dec 10: printed `.content`, which showed a raw list with a thinking `signature` when Claude thought before answering; now prints `.text`, like `simple_chatbot_1.py`. Tested with the question that broke | Facts, code |
| `raw/langchain-agent/check_models.py` | Lists the Claude models my API key can use | Context |
| `raw/langchain-agent/simple_chatbot_1-output-2026-12-10.txt` | Full output of `simple_chatbot_1.py`, run by Claude on Dec 10 with my new key | Evidence |
| `raw/langchain-agent/langchain-run.png` | Terminal-style image of that run (command plus the first part of the real answer) | Cover |
| `raw/langchain-agent/langchain-code.png` | Image of `simple_chatbot_2.py` with line numbers | Screenshot |
| `raw/langchain-agent/langchain-chatbot.ipynb` | Both chatbots as one Colab notebook (Claude made it Dec 10; same code, key from Colab Secrets instead of `.env`) | Live demo |
| Chat with me, Dec 10 | What we did in class, my answers | Facts, "In my words" |

My `.env` file (API key) is never copied into this repo.

## Original assignment
Not a graded assignment: in-class work learning the fundamentals of how to build an agent with LangChain and an LLM API. (me)

## Facts
- What it is: A chatbot written in Python with LangChain's `create_agent`, running on Claude (`claude-opus-5-5`) through the Anthropic API, with a system prompt telling it to be clear, concise, polite, and professional. (scripts)
- Who it's for (real or intended user): Class exercise. (me)
- Real client or class scenario: In-class work, not graded. (me)
- How it works:
  1. Loads my Anthropic API key from a `.env` file, so the key stays out of the code. (scripts)
  2. Connects to Claude through `ChatAnthropic` and builds an agent with `create_agent`, a system prompt, and no tools (`tools = []`). (scripts)
  3. `simple_chatbot_1.py` sends one question ("Explain Machine Learning for a college student.") and prints the answer. (simple_chatbot_1.py)
  4. `simple_chatbot_2.py` runs a chat loop in the terminal: it keeps a chat history so each new message has the earlier conversation as context, and it stops on "bye" or "exit". (simple_chatbot_2.py)
- Features:
  - Built in Python with LangChain's agent framework and the Anthropic API (scripts)
  - System prompt that sets the assistant's tone (scripts)
  - Remembers the conversation: each message is sent with the chat history (simple_chatbot_2.py)
  - Chat in the terminal; type "bye" or "exit" to stop (simple_chatbot_2.py)
  - API key kept in a `.env` file, out of the code (scripts)
- Tools (skill slugs): langchain, claude, python, ai-agents, api-integration, prompt-engineering (scripts)
- Numbers or evidence: Dec 10 run of `simple_chatbot_1.py` succeeded: Claude answered "Explain Machine Learning for a college student" with a structured explanation (what ML is, the three main types, how a model learns, key concepts, common algorithms, everyday examples). 50 lines of code in the chat version. (run output, script)
- Repo link: none of my own (clone of the professor's repo). Scripts are in this portfolio repo at `workspace/content/raw/langchain-agent/`.
- Demo link: Google Colab: https://colab.research.google.com/github/connorbeasley/ai-portfolio/blob/main/workspace/content/raw/langchain-agent/langchain-chatbot.ipynb (works once pushed; needs an Anthropic key in Colab Secrets)
- Solo or team; my part: Solo, with help from my professor. (me)
- Date completed (month and year): October 2026 (files dated Oct 27) (file dates)
- Is it still live and working today: Yes. My old API key was rejected on Dec 10; with a new key it runs. (Dec 10 run)
- Course label: "Artificial Intelligence: Principles and Applications" (registry decision)
- Title: "LangChain Chatbot (Claude)" (me)
- Honest framing: the agent has no tools, so it's a chatbot built on LangChain's agent setup, not an agent that takes actions.

## In my words
(My answers exactly as I gave them. Do not edit.)
- Why this matters to a business: A business would care because it shows you can write real software around LLMs, instead of just connecting blocks in a visual tool. An employer can trust you to build an agent that lives inside their product, handles custom logic like retrieval and memory, and fits into normal engineering practices such as version control, testing, and code review. That matters most to companies building AI features for customers, where reliability and customization count more than build speed.
- The hardest part: The hardest part was just the fact that I hadn't ever used langchain before
- How I solved it (or what I'd still fix): I solved it by asking questions in class and with AI in my off time to learn more about what I had built
- What I learned: I learned how to work with the langchain software and how it's a different way of building an agent compared to n8n or chatbase
- What I'd do differently next time: Nothing, it was my first time so I did my best

## Screenshots
| Raw file | New name | Shows | Alt text draft |
|---|---|---|---|
| `langchain-run.png` | 01-cover.png | A run and the start of Claude's answer | Terminal running simple_chatbot_1.py, with Claude's answer to "Explain Machine Learning for a college student" starting with what machine learning is and its three main types |
| `langchain-code.png` | 02-code.png | The chat version's code | The 50 lines of simple_chatbot_2.py: the Claude model, the agent with its system prompt, and a chat loop that saves each message to the chat history |

## Gaps
- [x] New API key (Dec 10) and run screenshot.
- [ ] Draft caution: my business answer mentions retrieval and testing; this project has memory (chat history) but no retrieval or tests, so the page shouldn't claim those.
