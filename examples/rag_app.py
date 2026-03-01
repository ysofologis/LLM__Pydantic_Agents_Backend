"""
RAG Application Example - Retrieval-Augmented Generation

This example demonstrates building a RAG application using embeddings.
"""

from typing import List
from pydantic import BaseModel
from pydantic_agents import BaseAgent, Embedder, InMemoryVectorStore, OPENAI_GPT_4O


class Document(BaseModel):
    """Document model for RAG."""

    id: str
    content: str
    metadata: dict


class RAGResponse(BaseModel):
    """Response model for RAG."""

    answer: str
    sources: List[str]


def main():
    """Run the RAG example."""
    # Sample documents
    documents = [
        Document(
            id="1",
            content="Pydantic AI is a modern framework for building AI agents with structured outputs.",
            metadata={"source": "pydantic_ai_docs"},
        ),
        Document(
            id="2",
            content="Vector embeddings represent text as numerical vectors for similarity search.",
            metadata={"source": "vector_store_docs"},
        ),
        Document(
            id="3",
            content="RAG combines retrieval with generation for more accurate AI responses.",
            metadata={"source": "rag_docs"},
        ),
    ]

    # Initialize vector store and embedder
    vector_store = InMemoryVectorStore()
    embedder = Embedder()

    # Index documents
    print("Indexing documents...")
    texts = [doc.content for doc in documents]

    import asyncio

    async def index():
        embeddings = await embedder.embed_many(texts)
        for i, embedding in enumerate(embeddings):
            vector_store.add(
                id=documents[i].id, vector=embedding, metadata=documents[i].model_dump()
            )

    asyncio.run(index())

    # Create RAG agent with knowledge base using the global constant
    rag_agent = BaseAgent(
        model=OPENAI_GPT_4O,
        system_prompt="You are a helpful assistant. Use the provided context to answer questions accurately.",
        output_type=RAGResponse,
    )

    # Query
    query = "What is RAG in AI?"
    print(f"\nQuery: {query}")

    # Search for relevant documents
    query_embedding = asyncio.run(embedder.embed_query(query))
    results = vector_store.search(query_embedding, k=2)

    print("\nRetrieved documents:")
    for doc_id, sim, meta in results:
        doc = next((d for d in documents if d.id == doc_id), None)
        if doc:
            print(f"  - {doc.content} (similarity: {sim:.2f})")

    # Build context from retrieved documents
    context = "\n".join(
        [
            f"Document {doc_id}:\n{doc.content}"
            for doc_id, _, _ in results
            for doc in documents
            if doc.id == doc_id
        ]
    )

    # Run RAG
    async def run_rag():
        result = await rag_agent.run(f"Question: {query}\n\nContext:\n{context}")
        print(f"\nAnswer: {result.answer}")
        print(f"Sources: {', '.join(result.sources)}")

    asyncio.run(run_rag())


if __name__ == "__main__":
    main()
