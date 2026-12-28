
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("Error")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"

role = "user"


prompt ="Describe Earth as Expert in Geologist"

message_system = {
    "role": "system",
    # System prompt defines the AI's behaviour and personality.
    "content": "You are a class 10 student "
}

message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]

# Temperature controls the randomness/creativity of AI responses.
# Lower value = more focused and predictable.
# Higher value = more varied and creative.
# 1 is a relatively creative setting.
response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=1
)

print(response.choices[0].message.content)
