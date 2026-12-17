from app.rag.retriever import retrieve
from app.rag.chunker import read_document, split_into_sentences, create_chunks
from app.rag.embeddings import create_embeddings
from app.rag.vector_store import create_vector_store

evaluation_data = [
    {
        "question": "How long does standard delivery take?",
        "relevant_chunks": {6}
    },
    {
        "question": "How many hours does the smartwatch battery last?",
        "relevant_chunks": {3}
    },
    {
        "question": "Can I return a product, and what conditions must it meet?",
        "relevant_chunks": {4}
    },
    {
        "question": "How will I receive my refund?",
        "relevant_chunks": {5}
    },
    {
        "question": "How long does express delivery take, and will I receive a tracking number?",
        "relevant_chunks": {6, 7}
    },
    {
        "question": "What is the deadline for sending back a purchased item?",
        "relevant_chunks": {4}
    },
    {
        "question": "Can I return an item if I have already used it?",
        "relevant_chunks": {4}
    },
    {
        "question": "Where will my refund money be sent?",
        "relevant_chunks": {5}
    }
]

document_paths = [
    "documents/faq.txt",
    "documents/product_manual.txt",
    "documents/refund_policy.txt",
    "documents/shipping_policy.txt"
]

all_chunks = []
for path in document_paths:
    text = read_document(path)
    sentences = split_into_sentences(text)
    chunks = create_chunks(sentences, chunk_size=3, overlap=1)
    all_chunks.extend(chunks)

embeddings = create_embeddings(all_chunks)
index = create_vector_store(embeddings)
print("Total Chhunks:",len(all_chunks))
thresholds = [0.80, 1.00, 1.20, 1.40, 1.60]

for threshold in thresholds:
    precision_scores = []
    recall_scores = []
    f1_scores = []
    print("\nTesting threshold:", threshold)
    for item in evaluation_data:
        question = item["question"] 
        expected_chunks = item["relevant_chunks"]
        retrieved_chunks = retrieve(question,index,all_chunks,k=2, distance_threshold=threshold )
        retrieved_ids = []
        for chunk_id, chunk_text in retrieved_chunks:
            retrieved_ids.append(int(chunk_id))
        retrieved_set = set(retrieved_ids)
        tp = len(expected_chunks & retrieved_set)
        fp = len(retrieved_set - expected_chunks)
        fn = len(expected_chunks - retrieved_set)
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0

        f1_score = (
            2 * precision * recall / (precision + recall)
            if (precision + recall) > 0
            else 0
        )
        precision_scores.append(precision)
        recall_scores.append(recall)
        f1_scores.append(f1_score)
        print("\nQuestion:", question)
        print("Expected chunks:", expected_chunks)
        print("Retrieved chunks:", retrieved_set)
        print("TP:", tp, "FP:", fp, "FN:", fn)
        print("Precision:", round(precision, 2))
        print("Recall:", round(recall, 2))
        print("F1-score:", round(f1_score, 2))
        print("-" * 50)
    average_precision = sum(precision_scores) / len(precision_scores)
    average_recall = sum(recall_scores) / len(recall_scores)
    average_f1 = sum(f1_scores) / len(f1_scores)

    print("\nMacro Average Precision:", round(average_precision, 2))
    print("Macro Average Recall:", round(average_recall, 2))
    print("Macro Average F1-score:", round(average_f1, 2))