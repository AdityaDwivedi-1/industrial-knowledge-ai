import chromadb

# Persistent database (saved on disk)
client = chromadb.PersistentClient(path="data/chroma")

# Create or load collection
collection = client.get_or_create_collection(
    name="industrial_documents"
)