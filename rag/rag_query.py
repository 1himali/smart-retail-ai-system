from langchain_community.document_loaders.text import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

loader = TextLoader("knowledge.txt")

documents = loader.load()

text_splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)

docs = text_splitter.split_documents(documents)

embedding = HuggingFaceEmbeddings()

db = Chroma.from_documents(docs, embedding)

query = "When is crowding highest?"

results = db.similarity_search(query)

print(results[0].page_content)