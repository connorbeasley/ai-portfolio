import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic

load_dotenv()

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

chat_history = []

print("Chat Assistant Ready! Type 'bye' or 'exit' to stop. \n")


while True:
    user_input = input("You:".strip())
    print()
    if user_input.lower() in ["bye", "exit"]:
        print("Assistant: Goodbye!")
        break

    messages = chat_history + [{"role": "user", "content": user_input}]
    result = agent.invoke({"messages": messages})

    try:
        reply = result["messages"][-1].content
    except Exception as e:
        reply = str(e)

    print(f" Assistant: {reply}\n ")
    print("-" * 60)

    #update the chat history
    chat_history.append({"role": "user", "content": user_input})
    chat_history.append({"role": "assistant", "content": reply})