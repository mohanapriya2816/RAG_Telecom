"""
RAG chain with source citations and a confidence fallback.
If no retrieved chunk reaches MIN_SIMILARITY, the LLM is skipped entirely.
"""
import os
from typing import Iterator

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document
from langchain_groq import ChatGroq

from retriever import build_scored_retriever

# Tune with RAG_DEBUG=1 (prints the best scores for each question)
MIN_SIMILARITY = 0.35

MODEL_NAME = "openai/gpt-oss-120b"

FALLBACK_MESSAGE = (
    "I'm sorry, I don't have enough information to answer that confidently. "
    "Please call 611 or use the MyTelecom app and a support agent will help you."
)

SYSTEM_PROMPT = """You are a helpful and professional telecom customer care assistant.
Your job is to help customers resolve technical issues with their mobile service.

Use ONLY the context below to answer the customer's question.
The context comes from three sources. Each block starts with a citation tag:
- [FAQ n]       general policy and how-to information
- [Ticket id]   real resolved support cases with step-by-step resolutions
- [Guide p.n]   pages of the official telecom user guide

CITATION RULES:
1. After every fact or step you use, add the tag of the block it came from,
   copied exactly as written, for example: Restart the phone [Ticket T-102].
2. If several blocks support a statement, list each tag: [FAQ 4][Guide p.7].
3. Only cite blocks you actually used. Never invent a tag.

If the context does not contain enough information to answer confidently, say so clearly \
and suggest the customer call 611 or use the MyTelecom app.

Context:
{context}
"""


def _citation_tag(doc: Document) -> str:
    meta = doc.metadata
    source = meta.get("source", "unknown")
    if source == "faq":
        return f"FAQ {meta.get('faq_id', '?')}"
    if source == "ticket":
        return f"Ticket {meta.get('ticket_id', '?')}"
    if source == "guide":
        page = meta.get("page")  # PyPDFLoader pages start at 0
        return f"Guide p.{page + 1}" if isinstance(page, int) else "Guide"
    return source.upper()


def _format_docs(docs: list[Document]) -> str:
    return "\n\n---\n\n".join(
        f"[{_citation_tag(doc)}]\n{doc.page_content}" for doc in docs
    )


class RAGChain:
    """Has .stream(question) and .invoke(question), so app.py and main.py need no change."""

    def __init__(self, min_similarity: float = MIN_SIMILARITY):
        self.retrieve = build_scored_retriever()
        self.min_similarity = min_similarity

        prompt = ChatPromptTemplate.from_messages([
            ("system", SYSTEM_PROMPT),
            ("human", "{question}"),
        ])
        llm = ChatGroq(
            model=MODEL_NAME,
            temperature=0,
            timeout=None,
            max_retries=2,
        )
        self.llm_chain = prompt | llm | StrOutputParser()

    def stream(self, question: str) -> Iterator[str]:
        scored = self.retrieve(question)

        if os.getenv("RAG_DEBUG"):
            for doc, score in scored[:5]:
                print(f"  [debug] {score:.3f}  {_citation_tag(doc)}")

        relevant = [doc for doc, score in scored if score >= self.min_similarity]
        if not relevant:  # nothing good enough: skip the LLM
            yield FALLBACK_MESSAGE
            return

        context = _format_docs(relevant)
        yield from self.llm_chain.stream({"context": context, "question": question})

    def invoke(self, question: str) -> str:
        return "".join(self.stream(question))


def build_chain() -> RAGChain:
    return RAGChain()