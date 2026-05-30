from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config.settings import settings


class ChunkingService:

    def __init__(self):

        self.text_splitter = RecursiveCharacterTextSplitter(

            chunk_size=settings.CHUNK_SIZE,

            chunk_overlap=settings.CHUNK_OVERLAP
        )

    def create_chunks(self, documents):

        chunks = []

        chunk_id = 0

        for doc in documents:

            split_chunks = self.text_splitter.split_text(
                doc["content"]
            )

            for chunk in split_chunks:

                chunks.append({

                    "content": chunk,

                    "source": doc["source"],

                    "chunk_id": chunk_id
                })

                chunk_id += 1

        return chunks