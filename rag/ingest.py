from dotenv import load_dotenv

from langchain_openai import OpenAIEmbeddings

from langchain_chroma import Chroma

load_dotenv()

# -----------------------------------
# Read SOC Playbook
# -----------------------------------

with open("docs/soc_playbook.txt", "r") as file:

    text = file.read()

# -----------------------------------
# Create Embeddings
# -----------------------------------

embedding = OpenAIEmbeddings()

# -----------------------------------
# Store in ChromaDB
# -----------------------------------

Chroma.from_texts(
    texts=[text],
    embedding=embedding,
    persist_directory="vector_db"
)

print("SOC playbook knowledge base created")