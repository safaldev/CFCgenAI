import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # read .the .env file
model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

llm = ChatGroq(model=model)
question = input("Ask a question: ")
response = llm.invoke(
    [
        ("system", "You are a friendly teacher from Nepal. Explain with one everyday Nepali example. Use at most 80 words."
        ),
        ("human", question)
    ]
)
print(response.content)