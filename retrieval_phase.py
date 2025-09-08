from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

openai_client = OpenAI()

embedding_model = OpenAIEmbeddings(model="text-embedding-3-large")

def process_query(query):
    vector_db = QdrantVectorStore.from_existing_collection(
        url="http://localhost:6333",
        collection_name="llm-from-scratch",
        embedding=embedding_model,
    )

    # get relevant chunks to answer the query from vector db
    print("Getting relevant chunks to answer the query from vector db")
    search_results = vector_db.similarity_search(query)

    context = "\n\n\n".join([f"Page Content: {result.page_content}\nPage Number: {result.metadata['page_label']}\nFile Location: {result.metadata['source']}" for result in search_results])

    # now pass only the relevant chunkc in prompt - rather than passing the whole document (RAG)
    SYSTEM_PROMPT = f"""
    You are a helpful assistant that can answer user query. 
    Also, let user know the page number if you are answering from the document where info is present.

    Context: {context}
    """

    # now make the open ai call to get the answer
    print("Making the open ai call to get the answer")
    openai_response = openai_client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query}
        ],
    )

    print("Open ai call completed", openai_response.choices[0].message.content)
    return openai_response.choices[0].message.content

# process_query("How LLM works?")
    