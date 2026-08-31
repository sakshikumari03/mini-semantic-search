# Theory Answers — FAISS and Semantic Search

## Q1. What is the difference between `IndexFlatL2` and `IndexFlatIP`?

FAISS provides different index types for performing vector similarity search. Two commonly used indexes are `IndexFlatL2` and `IndexFlatIP`.

### IndexFlatL2

`IndexFlatL2` performs an exact nearest-neighbor search using **L2 (Euclidean) distance**.

It calculates the distance between the query embedding and each stored embedding.

The important point is:

**Smaller L2 distance = More similar vectors**

For example:

```text
Query → Vector A → Distance = 0.20
Query → Vector B → Distance = 0.75
Query → Vector C → Distance = 1.40
```

Vector A is the most similar because it has the smallest distance.

### IndexFlatIP

`IndexFlatIP` uses **Inner Product (dot product)** to compare vectors.

The important point is:

**Higher inner product = More similar vectors**

For normalized vectors, inner product is equivalent to cosine similarity.

Therefore, `IndexFlatIP` is commonly used when we want to perform cosine-similarity-based search after normalizing the embeddings.

### Which one do we use in our project?

In our semantic search implementation, we use:

```python
index = faiss.IndexFlatL2(embedding_dimension)
```

So our FAISS search is based on **L2 distance**.

The workflow is:

```text
Query
  ↓
Query Embedding
  ↓
FAISS IndexFlatL2
  ↓
Calculate L2 distances
  ↓
Find smallest distances
  ↓
Return nearest indices
  ↓
Retrieve matching sentences
```

---

## Q2. Why do we normalize embeddings?

Normalization means converting a vector so that its length (magnitude) becomes 1.

For a vector:

```text
v = [v₁, v₂, v₃, ...]
```

its magnitude is:

```text
||v|| = √(v₁² + v₂² + v₃² + ...)
```

The normalized vector is:

```text
v_normalized = v / ||v||
```

After normalization:

```text
||v_normalized|| = 1
```

### Why is normalization useful?

Normalization removes the effect of the vector's magnitude and focuses the comparison on the **direction of the vectors**.

This is important when using **cosine similarity**.

Cosine similarity is:

```text
cosine similarity = (A · B) / (||A|| × ||B||)
```

If both vectors are normalized:

```text
||A|| = 1
||B|| = 1
```

so:

```text
cosine similarity = A · B
```

Therefore, after normalization, cosine similarity can be calculated using the inner product.

### Our implementation

In our project, embeddings are normalized before performing the vector comparison.

The typical FAISS workflow for cosine similarity is:

```python
faiss.normalize_L2(embeddings)
faiss.normalize_L2(query_embedding)
```

Then we can use:

```python
faiss.IndexFlatIP(embedding_dimension)
```

because inner product between normalized vectors is equivalent to cosine similarity.

### Important distinction in our project

If we are using:

```python
IndexFlatL2
```

then the search result is interpreted using **L2 distance**:

```text
Smaller distance → More similar
```

If we use normalized embeddings with:

```python
IndexFlatIP
```

then the result is interpreted using **cosine similarity**:

```text
Higher score → More similar
```

So normalization is especially important when implementing cosine-similarity search with `IndexFlatIP`.

---

## Q3. What does ANN mean?

ANN stands for **Approximate Nearest Neighbor**.

Nearest-neighbor search means finding the vectors that are closest or most similar to a given query vector.

For example:

```text
Query Vector
     ↓
Compare with stored vectors
     ↓
Find closest vectors
     ↓
Return Top-K results
```

### Why is approximation useful?

Suppose we have millions of document embeddings.

A simple exact search would compare the query against every stored vector.

This can become computationally expensive and slow as the number of vectors increases.

ANN algorithms improve search speed by avoiding an exhaustive comparison with every vector.

The result is usually:

```text
Exact Search
→ More computation
→ Potentially slower

Approximate Search
→ Less computation
→ Much faster for large datasets
```

There can be a small trade-off between speed and perfect accuracy, but ANN methods are very useful for large-scale vector search.

### Examples of ANN approaches

Some commonly used approaches include:

* HNSW
* IVF
* Product Quantization (PQ)
* IVF + PQ

These methods are designed to make vector similarity search faster for large datasets.

---

## Important Note: Are we using ANN in our project?

**No.**

In our current project, we are using:

```python
faiss.IndexFlatL2()
```

`IndexFlatL2` performs an **exact** nearest-neighbor search.

It does not use an approximate-nearest-neighbor algorithm.

This means FAISS compares the query against the vectors stored in the index and finds the exact nearest results according to L2 distance.

Therefore:

```text
IndexFlatL2
      ↓
Exact Nearest Neighbor Search
      ↓
Not ANN
```

ANN becomes more important when working with very large datasets where searching every vector individually becomes expensive.

---

# Summary

| Concept                   | Explanation                                   |
| ------------------------- | --------------------------------------------- |
| `IndexFlatL2`             | Exact search using L2/Euclidean distance      |
| `IndexFlatIP`             | Search using inner product                    |
| L2 distance               | Smaller value means more similar              |
| Inner product             | Higher value means more similar               |
| Normalization             | Makes vector magnitude equal to 1             |
| Cosine similarity         | Measures similarity based on vector direction |
| ANN                       | Approximate Nearest Neighbor search           |
| Our current FAISS index   | `IndexFlatL2`                                 |
| Our current search type   | Exact nearest-neighbor search                 |
| Is our current index ANN? | No                                            |
