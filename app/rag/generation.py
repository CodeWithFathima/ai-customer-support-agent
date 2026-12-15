import os   # os helps python to access env variables
from groq import Groq     # allows python to communicate with Groq API
from dotenv import load_dotenv # loads the variables stored in the .env file


load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=groq_api_key) # creates a client object and gives that client the key it needs to communicate with Groq




def generate_answer(question, context):
    messages= [
        {
            "role": "user",
            "content": f"""
            context : {context}
            
            customer question: {question}

            Answer the customers question using only the provided context.
            If the answer is not available in the context, clearly say:
            "Sorry, I couldn't find this information in our knowledge base."
            Do not make up an answer.
"""
        }
    ]
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages
    )
    answer=response.choices[0].message.content
    return answer