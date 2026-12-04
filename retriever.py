"""
Builds retrievers across all three Chroma collections:
  faq, tickets, guides
  build_retriever()         -> plain retriever, documents only (original)
  build_scored_retriever()  -> (document, similarity) pairs     (Exercise 2)
"""
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.runnables import RunnableLambda
from langchain_core.documents import Document

CHROMA_DIR  = "chroma_store"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def distance_to_similarity(distance: float) -> float:
    """Chroma returns squared L2 distance; MiniLM vectors have length 1,
    so cosine similarity = 1 - distance / 2  (about 1 = same meaning, 0 = unrelated)."""
    return 1.0 - distance / 2.0


def _open_store(name: str, embeddings) -> Chroma:
    return Chroma(
        collection_name=name,
        embedding_function=embeddings,
        persist_directory=CHROMA_DIR,
    )


def build_retriever(k_faq: int = 3, k_tickets: int = 3, k_guides: int = 3) -> RunnableLambda:
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)

    faq_retriever     = _open_store("faq", embeddings).as_retriever(search_kwargs={"k": k_faq})
    tickets_retriever = _open_store("tickets", embeddings).as_retriever(search_kwargs={"k": k_tickets})
    guides_retriever  = _open_store("guides", embeddings).as_retriever(search_kwargs={"k": k_guides})

    def retrieve(query: str) -> list[Document]:
        return (
            faq_retriever.invoke(query)
            + tickets_retriever.invoke(query)
            + guides_retriever.invoke(query)
        )

    return RunnableLambda(retrieve)


def build_scored_retriever(k_faq: int = 3, k_tickets: int = 3, k_guides: int = 3):
    """Returns a function: query -> [(Document, similarity), ...] sorted best first."""
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    stores = [
        (_open_store("faq", embeddings), k_faq),
        (_open_store("tickets", embeddings), k_tickets),
        (_open_store("guides", embeddings), k_guides),
    ]

    def retrieve(query: str) -> list[tuple[Document, float]]:
        results = []
        for store, k in stores:
            for doc, distance in store.similarity_search_with_score(query, k=k):
                results.append((doc, distance_to_similarity(distance)))
        results.sort(key=lambda pair: pair[1], reverse=True)
        return results

    return retrieve