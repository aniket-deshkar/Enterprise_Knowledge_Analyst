from agno.agent import AgentMemory
from agno.memory.db.sqlite import SqliteMemoryDb
from agno.knowledge.pdf import PDFKnowledgeBase
from agno.vectordb.lancedb import LanceDb
from agno.knowledge.embedder.google import GeminiEmbedder
import os
from dotenv import load_dotenv

load_dotenv()

# We will use SQLite for agent session memory (Conversation History)
def get_agent_memory() -> AgentMemory:
    return AgentMemory(
        db=SqliteMemoryDb(
            table_name="agent_memory",
            db_file="tmp/agent_memory.db"
        ),
        create_user_memories=True,
        create_session_summary=True
    )

# We use LanceDB for Document Recall (Knowledge Base) with Gemini embeddings
def get_pdf_knowledge_base(pdf_path: str) -> PDFKnowledgeBase:
    vectordb = LanceDb(
        table_name="enterprise_documents",
        uri="tmp/lancedb",
        embedder=GeminiEmbedder(id="models/text-embedding-004")
    )

    knowledge_base = PDFKnowledgeBase(
        path=pdf_path,
        vector_db=vectordb,
    )

    # Load knowledge base
    knowledge_base.load(recreate=False)
    return knowledge_base

