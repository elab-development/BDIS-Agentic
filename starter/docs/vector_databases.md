# Vector Databases

## What a vector database stores

A vector database stores embeddings together with an id, the original text and metadata such as the source file. Its main operation is finding the stored vectors that are closest to the vector of a query.

## Distance in Chroma

When a Chroma collection is configured with cosine space, the distance is equal to 1 minus the cosine similarity. A distance of 0 means that two vectors point in exactly the same direction. A smaller distance means that the texts are more similar in meaning.

## Approximate search

For large collections the database does not compare the query with every vector. It uses an index such as HNSW, a layered graph that finds approximate nearest neighbors very quickly. The result may occasionally miss the true closest vector, which is an accepted trade-off.

## Choices

Chroma runs inside the Python process and is installed with pip. Qdrant runs as a separate server. The extension pgvector adds vector search to a PostgreSQL database.
