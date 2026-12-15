from fastapi import FastAPI
from pydantic import BaseModel

from app.rag.chunker import read_document,split_into_sentences,create_chunks
from app.rag.embeddings import create_embeddings
from app.rag.vector_store import create_vector_store
from app.rag.retriever import retrieve
from app.rag.generation import generate_answer

app = FastAPI()
class ChatRequest(BaseModel):
    question : str

# prepare the knowledge base
document_path = [
    "documents/faq.txt",
    "documents/product_manual.txt",
    "documents/refund_policy.txt",
    "documents/shipping_policy.txt"    
]
all_chunks = []
for path in document_path:
    text = read_document(path)

    sentances = split_into_sentences(text)

    chunks = create_chunks(sentances, chunk_size=3, overlap=1)

    all_chunks.extend(chunks)  # add all items from another list
print("Total chunks:",len(all_chunks))
for i, chunk in enumerate(all_chunks):
    print(f"\nChunk ID:  {i}")
    print(chunk)

embeddings = create_embeddings(all_chunks)
index = create_vector_store(embeddings)


@app.post('/chat')
def chat(request:ChatRequest):
    results = retrieve(request.question, index, all_chunks, k=2)
    if not results:
        answer = "Sorry, I couldn't find this information in our knowledge base."
    else:
        context = "\n\n".join(
            chunk_text for chunk_id,chunk_text in results
        )
        answer = generate_answer(request.question,context)
    return {
        "question": request.question,
        "retrieved_chunks" : [
            {
                "chunk_id":int(chunk_id),
                "content": chunk_text
            }
            for chunk_id,chunk_text in results
        ],
        "answer": answer
    }