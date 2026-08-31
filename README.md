# Semantic Search Engine using Embeddings and FAISS

## 1. Project Overview

This project implements a simple **Semantic Search Engine** using text embeddings and FAISS.

Unlike traditional keyword-based search, semantic search retrieves information based on the **meaning and similarity of the text**.

The project converts sentences from a knowledge base into numerical embeddings, stores them in a FAISS vector index, and retrieves the most relevant sentences for a user's query.

---

## 2. Objective

The main objective of this project is to understand and implement the basic workflow of a semantic search system:

* Convert text into embeddings.
* Store embeddings in a vector index.
* Convert a user query into an embedding.
* Search for similar vectors using FAISS.
* Retrieve the most relevant sentences from the knowledge base.
* Understand vector similarity and nearest-neighbor search.

---

## 3. Technologies Used

* **Python** – Programming language
* **Sentence Transformers** – Used to generate text embeddings
* **FAISS** – Used for vector similarity search
* **NumPy** – Used for numerical operations
* **Jupyter Notebook** – Used for experimentation and implementation

---

## 4. How Semantic Search Works

The semantic search process follows these steps:

```text
Knowledge Base
      ↓
Generate Embeddings
      ↓
Create FAISS Index
      ↓
Store Embeddings
      ↓
User Query
      ↓
Generate Query Embedding
      ↓
Search FAISS Index
      ↓
Retrieve Top-K Similar Results
      ↓
Display Relevant Sentences
```

The important difference from keyword search is that the system compares the **vector representations of the text**, allowing it to find semantically similar sentences even when the exact words are different.

---

## 5. Project Structure

```text
semantic-search-project/
│
├── data/
│   └── knowledge_base.py
│
├── semantic_search.ipynb
├── semantic_search.py
├── theory_answers.md
├── README.md
├── requirements.txt
└── .gitignore
```

### File Description

| File/Folder             | Description                                                 |
| ----------------------- | ----------------------------------------------------------- |
| `data/`                 | Contains the knowledge-base data                            |
| `knowledge_base.py`    | Contains the sentences used for searching                   |
| `semantic_search.ipynb` | Main notebook containing the implementation and experiments |
| `semantic_search.py`    | Python script containing the semantic search implementation |
| `theory_answers.md`     | Theory answers related to FAISS and semantic search         |
| `README.md`             | Project documentation                                       |
| `requirements.txt`      | Required Python libraries                                   |
| `.gitignore`            | Files and folders excluded from Git                         |

---

## 6. Embeddings

An embedding is a numerical representation of text.

The embedding model converts each sentence into a vector containing numerical values.

For example:

```text
Sentence
   ↓
Embedding Model
   ↓
Numerical Vector
```

Semantically similar sentences should have similar vector representations.

These vectors are then used by FAISS for similarity search.

---

## 7. FAISS Implementation

FAISS is used to perform vector similarity search.

The project uses:

```python
faiss.IndexFlatL2()
```

`IndexFlatL2` performs an exact nearest-neighbor search using **L2 (Euclidean) distance**.

For L2 distance:

```text
Smaller distance → More similar
```

The FAISS search returns two important values:

```python
distances, indices = index.search(query_embedding, k)
```

### `distances`

Contains the distance between the query embedding and the retrieved embeddings.

### `indices`

Contains the positions of the matching vectors in the FAISS index.

The indices are used to retrieve the corresponding sentences from the knowledge base.

---

## 8. Example

Suppose the knowledge base contains:

```text
Python is a programming language.
Pandas is used for data analysis.
FAISS is used for vector similarity search.
Machine learning uses data to learn patterns.
```

If the user enters a query such as:

```text
Which tool is used for similarity search?
```

The query is converted into an embedding and searched against the FAISS index.

The system retrieves the sentence that is most semantically related to the query:

```text
FAISS is used for vector similarity search.
```

The result is retrieved based on vector similarity rather than exact keyword matching.

---

## 9. Top-K Search

The project uses Top-K retrieval to return the most relevant results.

For example:

```python
k = 3
```

means that FAISS returns the three nearest vectors to the query.

The returned indices are then mapped back to the original sentences.

```text
Query
  ↓
FAISS Search
  ↓
Top 3 Similar Vectors
  ↓
Corresponding Sentences
```

---

## 10. Running the Project

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd semantic-search-project
```

### Step 2: Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate it:

**Linux/macOS:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Python Script

```bash
python semantic_search.py
```

### Step 5: Run the Notebook

Open:

```text
semantic_search.ipynb
```

in Jupyter Notebook or VS Code and execute the cells sequentially.

---

## 11. Key Concepts Learned

Through this project, the following concepts were implemented and understood:

* Text embeddings
* Semantic search
* Vector representations
* Vector similarity
* L2 distance
* FAISS
* `IndexFlatL2`
* Nearest-neighbor search
* Top-K retrieval
* Query embeddings
* Mapping FAISS indices back to original text
* Difference between keyword search and semantic search
* Basic vector search pipeline

---

## 12. Limitations

This project is a basic semantic search implementation.

Some limitations include:

* The knowledge base is relatively small.
* `IndexFlatL2` performs exact search and may become slower with very large datasets.
* Search quality depends on the embedding model.
* The system retrieves relevant text but does not generate natural-language answers.
* No advanced reranking mechanism is implemented.

---

## 13. Future Improvements

The project can be extended by:

* Using a larger document collection.
* Adding document chunking.
* Using more advanced FAISS indexes.
* Implementing Approximate Nearest Neighbor (ANN) search.
* Adding metadata filtering.
* Adding a reranking step.
* Integrating an LLM.
* Converting the project into a complete RAG pipeline.
* Building a user interface for the search engine.

---

## 14. Conclusion

This project demonstrates the fundamental working of a semantic search engine.

Text is first converted into embeddings, the embeddings are stored in a FAISS index, and a user's query is also converted into an embedding. FAISS then finds the nearest vectors and returns their indices and distances.

The corresponding sentences are retrieved from the knowledge base and presented as the most relevant search results.

This project provides a foundation for understanding more advanced applications such as **vector databases, RAG systems, document search, and AI-powered question-answering systems**.
