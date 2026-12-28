
# ==========================================
# 1. IMPORT REQUIRED LIBRARIES
# ==========================================

import os
from dotenv import load_dotenv
from groq import Groq


# ==========================================
# 2. LOAD API KEY FROM .env FILE
# ==========================================

load_dotenv()  # Reads environment variables from .env

# Retrieve the API key
my_api_key = os.getenv("GROQ_API_KEY")

# Check whether the API key exists
if not my_api_key:
    raise ValueError("API key not found!")


# ==========================================
# 3. CREATE GROQ CLIENT
# ==========================================

# Establish connection with Groq using API key
client = Groq(api_key=my_api_key)


# ==========================================
# 4. SELECT AI MODEL
# ==========================================

model = "openai/gpt-oss-20b"


# ==========================================
# 5. CREATE USER PROMPT
# ==========================================

role = "user"
prompt = "What is AI Engineer?"


# ==========================================
# 6. CREATE MESSAGE DICTIONARY
# ==========================================

message = {
    "role": role,
    "content": prompt
}


# ==========================================
# 7. STORE MESSAGE INSIDE A LIST
# ==========================================

messages = [message]


# ==========================================
# 8. SEND REQUEST TO GROQ API
# ==========================================

response = client.chat.completions.create(
    model=model,
    messages=messages
)


# ==========================================
# 9. EXTRACT AI RESPONSE
# ==========================================

answer = response.choices[0].message.content


# ==========================================
# 10. PRINT RESULT
# ==========================================

print("AI RESPONSE:")
print(answer)
