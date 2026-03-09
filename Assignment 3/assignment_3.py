from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

load_dotenv()

# Initialize GPT model
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

# Store chat history
chat_history = []

def chat_with_assistant(user_input):
    global chat_history

    # Add user message
    chat_history.append(HumanMessage(content=user_input))

    # Send full conversation history
    response = llm.invoke(chat_history)

    # Store assistant response
    chat_history.append(AIMessage(content=response.content))

    return response.content


def main():

    print("🤖 GPT Conversational Assistant (type 'exit' to quit)\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        answer = chat_with_assistant(user_input)

        print("Assistant:", answer)
        print()


if __name__ == "__main__":
    main()