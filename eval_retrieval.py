"""
Retrieval-quality eval: top-k recall on the 'tickets' collection.
  python eval_retrieval.py --list   # print the tickets so you can pick IDs
  python eval_retrieval.py          # run the evaluation
"""
import os
import sqlite3
import sys

os.environ["TRANSFORMERS_VERBOSITY"] = "error"

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from retriever import CHROMA_DIR, EMBED_MODEL, distance_to_similarity

DB_PATH = os.path.join("data", "tickets.db")
K = 3

# (question in your OWN words, ticket_id that should come back)
TEST_CASES = [
    ("My internet crawls after using up my plan data",             "T-102"),
    ("Calls cut out at home but the signal bars look fine",        "T-103"),
    ("I'm flying abroad next week, how do I get roaming on?",      "T-201"),
    ("Got billed roaming even though I bought a pack",             "T-202"),
    ("There's a subscription on my bill I never ordered",          "T-303"),
    ("Phone says no SIM after rebooting",                          "T-401"),
    ("I want to make calls over home Wi-Fi",                       "T-501"),
    ("Can I use another operator's SIM in my phone?",              "T-502"),
    ("I can get texts but not send any",                           "T-601"),
    ("Forgot my voicemail PIN",                                    "T-602"),
]


def load_tickets() -> list[tuple]:
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT ticket_id, category, issue_type, description "
        "FROM tickets WHERE status = 'resolved'"
    ).fetchall()
    conn.close()
    return rows


def list_tickets() -> None:
    for ticket_id, category, issue_type, description in load_tickets():
        print(f"{ticket_id} | {category} | {issue_type} | {description[:70]}")


def evaluate() -> None:
    todo = [q for q, t in TEST_CASES if t == "FILL_ME"]
    if todo:
        print(f"{len(todo)} test case(s) still have FILL_ME as the ticket id.")
        sys.exit(1)

    valid_ids = {str(row[0]) for row in load_tickets()}
    bad = [t for _, t in TEST_CASES if str(t) not in valid_ids]
    if bad:
        print(f"These expected ids are not resolved tickets in the database: {bad}")
        sys.exit(1)

    store = Chroma(
        collection_name="tickets",
        embedding_function=HuggingFaceEmbeddings(model_name=EMBED_MODEL),
        persist_directory=CHROMA_DIR,
    )
    if store._collection.count() == 0:
        print("The 'tickets' collection is empty. Run: python ingest_tickets.py")
        sys.exit(1)

    hits = 0
    for question, expected in TEST_CASES:
        results = store.similarity_search_with_score(question, k=K)
        ids = [str(doc.metadata.get("ticket_id")) for doc, _ in results]
        top_score = distance_to_similarity(results[0][1])

        found = str(expected) in ids
        hits += found
        rank = f"rank {ids.index(str(expected)) + 1}" if found else "not in top 3"
        print(f"{'PASS' if found else 'MISS'}  {rank:<13} top-score {top_score:.2f}  | {question}")
        if not found:
            print(f"      expected {expected}, got {ids}")
        if len(set(ids)) < len(ids):
            print("      WARNING: duplicate tickets in results. Re-run ingest_tickets.py.")

    print(f"\nRecall@{K}: {hits}/{len(TEST_CASES)} = {hits / len(TEST_CASES):.0%}")


if __name__ == "__main__":
    if "--list" in sys.argv:
        list_tickets()
    else:
        evaluate()