import os   # os helps python to access env variables
from groq import Groq     # allows python to communicate with Groq API
from dotenv import load_dotenv # loads the variables stored in the .env file


load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=groq_api_key) # creates a client object and gives that client the key it needs to communicate with Groq





def generate_answer(question, context):
    messages = [
        {
            "role": "system",
            "content": """
You are a helpful customer support assistant.

Rules:
1. Answer using only the provided context.
2. Understand the meaning of the policy and apply it to the customer's question.
3. Compare numerical values when necessary.
4. If a customer asks about a period beyond a stated policy limit,
   clearly explain that it is outside the allowed period.
5. Do not make up information.
6. If the context does not contain enough information to answer,
   respond exactly:
   Sorry, I couldn't find this information in our knowledge base.
"""
        },
        {
            "role": "user",
            "content": f"""
Context:
{context}

Customer question:
{question}

Provide a clear and concise answer.
"""
        }
    ]

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages
    )

    answer = response.choices[0].message.content
    return answer
