from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

# SOURCE DOCUMENT
documents = [
    Document(page_content="LangChain helps developers build LLM applications easily."),
    Document(page_content="Chroma is a vector database optimized for LLM-based search."),
    Document(page_content="Embeddings convert text into high-dimensional numerical vectors."),
    Document(page_content="OpenAI provides powerful embedding models."),
]

embeddings=HuggingFaceEmbeddings()

vector_store=Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    collection_name="my_collection"   
)

# convert vectorstore into a retriever
retriever=vector_store.as_retriever(search_kwargs={'k':2})

query="what is chroma used for?"

results=retriever.invoke(input=query)

for i, docs in enumerate(results):
    print(i,docs)

