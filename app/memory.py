from app.embedding import get_embedding
from app.database import save_memory_db, get_memory_by_ids, SessionLocal, Memory
from app.vector_store import add_vector, search_vector
from app.rag import generate_answer
from app.memory_layers import add_to_working_memory, get_working_memory

def store_memory(text):
    # 1. Working memory
    add_to_working_memory(text)

    # 2. Short-term DB
    db_id = save_memory_db(text)

    return {
        "message": "Stored in working + short-term memory",
        "id": db_id
    }


def promote_to_long_term(memory_id, text):
    vec = get_embedding(text)

    # Add to FAISS
    add_vector(vec, memory_id)

    # Update DB flag
    db = SessionLocal()
    mem = db.query(Memory).filter(Memory.id == memory_id).first()
    if mem:
        mem.is_long_term = True
        db.commit()
    db.close()


# 🔹 SEARCH MEMORY
def retrieve_memory(query):
    vec = get_embedding(query)

    ids = search_vector(vec)
    records = get_memory_by_ids(ids)

    texts = []
    for r in records:
        texts.append(r.content)

        # Promote if not long-term
        if not r.is_long_term:
            promote_to_long_term(r.id, r.content)

    return {
        "query": query,
        "results": texts,
        "working_memory": get_working_memory()
    }


def ask_memory(query):
    vec = get_embedding(query)

    ids = search_vector(vec)
    records = get_memory_by_ids(ids)
    texts = [r.content for r in records]

    working_texts = get_working_memory()

    # 🔥 Combine context
    all_context = working_texts + texts

    # 🔥 SIMPLE RELEVANCE CHECK
    if len(all_context) == 0:
        use_memory = False
    else:
        # if similarity weak → ignore memory
        use_memory = True if len(texts) > 0 else False

    answer = generate_answer(query, all_context if use_memory else [])

    return {
        "query": query,
        "answer": answer,
        "context_used": all_context if use_memory else [],
        "mode": "memory" if use_memory else "general"
    }