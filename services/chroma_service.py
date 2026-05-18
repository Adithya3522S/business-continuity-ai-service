import chromadb
import uuid

from sentence_transformers import SentenceTransformer

# Initialize ChromaDB client
client = chromadb.PersistentClient(
    path="./chroma_data",
    settings=chromadb.Settings(
        anonymized_telemetry=False
    )
)

# Create or get collection
collection = client.get_or_create_collection(
    name="incident_memory"
)

# Embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


class ChromaService:

    @staticmethod
    def add_incident(incident):

        try:

            # Prevent duplicate storage
            existing = collection.get()

            existing_docs = existing.get(
                "documents",
                []
            )

            if incident in existing_docs:

                return

            # Generate embedding
            embedding = embedding_model.encode(
                incident
            ).tolist()

            # Store in ChromaDB
            collection.add(
                documents=[incident],
                embeddings=[embedding],
                ids=[str(uuid.uuid4())]
            )

        except Exception as e:

            print("Add Incident Error:", str(e))

    @staticmethod
    def search_similar(
        incident,
        top_k=3
    ):

        try:

            count = collection.count()

            if count == 0:

                return []

            # Generate embedding
            embedding = embedding_model.encode(
                incident
            ).tolist()

            # Search similar incidents
            results = collection.query(
                query_embeddings=[embedding],
                n_results=min(top_k, count)
            )

            return results.get(
                "documents",
                [[]]
            )[0]

        except Exception as e:

            print("Search Error:", str(e))

            return []