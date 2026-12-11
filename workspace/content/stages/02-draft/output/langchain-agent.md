# Draft: langchain-agent
Status: approved
Registry id: 3

## title
LangChain Chatbot (Claude)

## course_label
Artificial Intelligence: Principles and Applications

## summary
A Python chatbot built with LangChain and Claude that answers questions and remembers the conversation, written as code instead of in a visual tool.

## business_problem
Companies adding AI features to their own products can't always use visual tools like n8n or Chatbase, because the assistant has to live inside their software and follow their own logic. That takes developers who can write the code around an LLM themselves.

This chatbot is that foundation in about 50 lines of Python: it connects to Claude through the Anthropic API, sets the assistant's behavior with a system prompt, and keeps the chat history so follow-up questions make sense. Because it's plain code, it can live in version control and grow with custom logic, which matters most where reliability and customization count more than build speed.

## tools
langchain, claude, python, ai-agents, api-integration, prompt-engineering

## key_features
Built in Python with LangChain's agent framework and Claude through the Anthropic API
A system prompt that keeps answers clear, concise, and professional
Remembers the conversation by sending the chat history with each new message
Chats live in the terminal; type "bye" or "exit" to stop
Keeps the API key in a .env file, out of the code

## role
I built it solo in class while we learned the fundamentals of building an agent with LangChain and an LLM API, with help from my professor. I wrote two versions: one that sends a single question and prints Claude's answer, and one that runs a live chat and keeps the history. The agent has no tools yet, so it answers and remembers but doesn't take actions.

## challenge
The hardest part was that I had never used LangChain before. I worked through it by asking questions in class and, in my own time, using AI to learn more about what I had built.

## lessons_learned
I learned how to work with LangChain, and how writing an agent in code is a different way of building one than n8n or Chatbase. Instead of connecting blocks in a visual tool, every step, from the model to the chat history, is a line of Python I can read and change. It was my first time using it, so I focused on doing my best with the fundamentals.

## image
img/projects/langchain-agent/01-cover.png

## image_alt
Terminal running simple_chatbot_1.py, with Claude's answer to "Explain Machine Learning for a college student" starting with what machine learning is and its three main types

## screenshots
| order | image | alt_text | caption |
|---|---|---|---|
| 1 | img/projects/langchain-agent/02-code.png | The 50 lines of simple_chatbot_2.py: the Claude model, the agent with its system prompt, and a chat loop that saves each message to the chat history | The chat version: the model, the agent's system prompt, and a loop that saves every message to the chat history. |

## github_url
https://github.com/connorbeasley/ai-portfolio/tree/main/workspace/content/raw/langchain-agent

## demo_url
https://colab.research.google.com/github/connorbeasley/ai-portfolio/blob/main/workspace/content/raw/langchain-agent/langchain-chatbot.ipynb

## demo_label
Run it in Colab

## demo_note
Needs an Anthropic API key saved in Colab Secrets as ANTHROPIC_API_KEY. The last cell is a live chat.

## date_completed
2026-10-01

## Interview prep
### 30-second pitch
In class we learned how to build an agent in code with LangChain and an LLM API. I wrote a chatbot in Python that connects to Claude, sets its behavior with a system prompt, and keeps the chat history so follow-up questions have context. It's about 50 lines, and I can run it live in Colab. It shows the difference between building an agent in code and in visual tools like n8n or Chatbase, which I also used this semester.

### Likely questions
| Question | Answer notes (bullets, my facts only) |
|---|---|
| How much did AI do? | Solo, with help from my professor in class; I used AI in my own time to understand what I had built. |
| Is it really an agent? | It uses LangChain's `create_agent`, but with `tools = []`, so it's a chatbot. Adding tools (like a search or a calculator) is what would let it take actions. |
| How does it remember the conversation? | `chat_history` is a list; each turn, the new message is added to the history and the whole list is sent to Claude, then both the question and the reply are appended. |
| Why keep the key in `.env`? | So the key never appears in the code or on GitHub; `.gitignore` keeps `.env` out of the repo. |
| Why would a business care? | Companies building AI into their own products need people who can write the code around an LLM, not only connect blocks in a visual tool. |
| What would you change? | It was my first time with LangChain, so I focused on the fundamentals. A next step would be adding tools. |
| How is it different from n8n or Chatbase? | Those are visual or hosted tools; here every step is Python I can read, change, and keep in version control. |

### Things to show live
- "Run it in Colab": run the cells, then type a question into the live chat and a follow-up that depends on the first answer (shows memory).
- The code image: walk through the model, the agent, and the chat loop.

### Weak spots to be ready for
- No tools yet, so it can't search or act on its own.
- My business answer mentioned retrieval and testing; this project has memory but no retrieval or tests. Don't claim those for this project.
- The project started from my professor's `langchain_project_1` repo; my files are the two chatbots.
- My first API key stopped working; I made a new one on Dec 10. Colab needs the key in Secrets, and each run costs a few cents.
- Bug found Dec 10 in Colab: the chat printed `.content`, so when Claude "thought" first, the reply showed as a raw list with a `signature`. Fixed by printing `.text` (what `simple_chatbot_1.py` already did). Good story: testing found it, one-word fix.
- Small quirks if asked: `simple_chatbot_2` was saved without `.py` in my folder, and `input("You:".strip())` strips the prompt text, not the user's input.
