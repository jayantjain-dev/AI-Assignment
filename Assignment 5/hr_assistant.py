
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from dotenv import load_dotenv
import os

load_dotenv()

DB_PATH = "vector_db"

embeddings = OpenAIEmbeddings()

vector_store = FAISS.load_local(DB_PATH, embeddings, allow_dangerous_deserialization=True)

retriever = vector_store.as_retriever()

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0
)

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type="stuff"
)

print("\n🤖 HR Assistant Ready! Ask your questions (type 'exit' to quit)\n")

while True:
    query = input("You: ")

    if query.lower() in ["exit", "quit"]:
        break

    response = qa_chain.run(query)

    print("\nAssistant:", response)
    print()
