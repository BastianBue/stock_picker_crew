from crewai.memory import EntityMemory
from crewai.memory.storage.rag_storage import RAGStorage

entity_memory = EntityMemory(
    storage=RAGStorage(
        embedder_config={
            "provider": "openai",
            "model": 'text-embedding-3-small'
        },
        type="short_term",
        path="./memory/"
    )
)
