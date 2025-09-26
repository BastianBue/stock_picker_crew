from crewai.memory import ShortTermMemory
from crewai.memory.storage.rag_storage import RAGStorage

short_term_memory = ShortTermMemory(
    storage=RAGStorage(
        embedder_config={
            "provider": "openai",
            "model": 'text-embedding-3-small'
        },
        type="short_term",
        path="./memory/"
    )
)
