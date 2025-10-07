from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

# Initialize Gemini model
model = ChatAnthropic(model="gemini-2.5-flash")


result = model.invoke("Who is the Prime Minister of India?")

print(result.content)
