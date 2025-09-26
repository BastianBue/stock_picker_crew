from crewai.memory import LongTermMemory
from crewai.memory.storage.ltm_sqlite_storage import LTMSQLiteStorage


long_term_memory = LongTermMemory(
    storage=LTMSQLiteStorage(
        db_path="./memory/long_term_memory_storage.db"
    )
)