from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

# Initialize Gemini model
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# Invoke the model
result = model.invoke("Who is the Prime Minister of India?")

# Print the result
print(result.content)
