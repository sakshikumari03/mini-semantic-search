import faiss

from sentence_transformers import SentenceTransformer
from data.knowledge_base import knowledge_base


MODEL_NAME = "all-MiniLM-L6-v2"
EMBEDDING_DIM = 384
TOP_K = 3


model = SentenceTransformer(MODEL_NAME)


embeddings = model.encode(
    knowledge_base,
    convert_to_numpy=True
)

embeddings = embeddings.astype("float32")

faiss.normalize_L2(embeddings)


index = faiss.IndexFlatL2(EMBEDDING_DIM)

index.add(embeddings)

assert index.ntotal == len(knowledge_base)


def semantic_search(query, k=TOP_K):
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    query_embedding = query_embedding.astype("float32")

    faiss.normalize_L2(query_embedding)

    distances, indices = index.search(
        query_embedding,
        k
    )

    return distances[0], indices[0]


def display_results(distances, indices):
    print("\nTop 3 Results")
    print("-" * 100)
    print(f"{'Rank':<8}{'Score':<15}Matched Sentence")
    print("-" * 100)

    for rank, (distance, idx) in enumerate(
        zip(distances, indices),
        start=1
    ):
        print(
            f"{rank:<8}"
            f"{distance:<15.4f}"
            f"{knowledge_base[idx]}"
        )

    print("-" * 100)


def print_header():
    print("=" * 60)
    print("           MINI SEMANTIC SEARCH ENGINE")
    print("=" * 60)
    print(f"Embedding Model : {MODEL_NAME}")
    print("Vector Store    : FAISS IndexFlatL2")
    print(f"Embedding Dim   : {EMBEDDING_DIM}")
    print(f"Vectors Stored  : {index.ntotal}")
    print("=" * 60)
    print("Type 'exit' to quit.")


def main():
    print_header()

    while True:
        query = input("\nEnter your query: ").strip()

        if query.lower() == "exit":
            print("\nThank you for using the Mini Semantic Search Engine!")
            break

        if not query:
            print("Please enter a valid query.")
            continue

        distances, indices = semantic_search(query)

        display_results(distances, indices)


if __name__ == "__main__":
    main()