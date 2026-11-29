# RAG Design Notes

## Chunking

Documents are split into chunks of about 150 words with an overlap of 30 words between neighboring chunks. Very large chunks mix several topics, so the embedding becomes vague. Very small chunks lose context, so a retrieved chunk may not contain a full answer. The overlap protects sentences that fall on the border between two chunks.

## Retrieval

The prototype retrieves the 3 closest chunks for every question. Chunks that are farther than a maximum distance are ignored, so the assistant can admit that it has no answer instead of guessing.

## Prompt rules

The assistant must answer only from the retrieved context. When the context is not sufficient, it replies that it could not find the answer in the provided documents. Every answer ends with the names of the source files.
