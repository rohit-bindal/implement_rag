from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore

from dotenv import load_dotenv
load_dotenv()

# store the data in the vector database

# Step 1 : Load the pdf using langchain's pypdf
loader = PyPDFLoader(
    "LLMs.pdf",
    mode="page",
)

docs = loader.load()

# Step 2 : Split the pdf into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
texts = text_splitter.split_documents(docs)

# Step 3 : Define embedding model
embedding_model = OpenAIEmbeddings(model="text-embedding-3-large")

# Step 4 : Store the data in the vector database
vectorestore = QdrantVectorStore.from_documents(
    documents=texts,
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="llm-from-scratch",
)

# done, now you have vectors stored for your pdf