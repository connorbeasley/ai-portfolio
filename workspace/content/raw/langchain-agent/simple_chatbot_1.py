import os
import sys
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic

load_dotenv()

# Windows terminals default to cp1252, which can't print symbols like → or emojis
sys.stdout.reconfigure(encoding="utf-8")

api_key = os.getenv("ANTHROPIC_API_KEY")

model = ChatAnthropic(
    model = "claude-opus-5-5",
    api_key = api_key,
    max_tokens = 16000
)

agent = create_agent(
    model = model,
    tools = [],
    system_prompt=(
        "You are a helpful chat assistant. Be clear, concise, and polite. " \
        "Understand the user's intent and respond directly. Stay professional."
    )
)

result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "Explain Machine Learning for a college student."
            }
        ]
    }
)

print(result["messages"][-1].text)
