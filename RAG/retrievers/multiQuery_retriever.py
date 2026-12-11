from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from langchain_classic.retrievers import MultiQueryRetriever
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

llm=HuggingFaceEndpoint()
model=ChatHuggingFace(llm)

documents = [
    Document(page_content="Machine learning is a subset of artificial intelligence that enables computers to learn patterns from data and make predictions without being explicitly programmed."),

    Document(page_content="Deep learning is a specialized branch of machine learning that uses artificial neural networks with multiple layers to learn complex patterns from large datasets."),

    Document(page_content="Natural Language Processing (NLP) allows computers to understand, interpret, and generate human language. It is commonly used in chatbots, translation, and text summarization."),

    Document(page_content="Large Language Models (LLMs) are deep learning models trained on massive amounts of text data. They can perform tasks such as question answering, text generation, summarization, and translation.")
]

embeddings=HuggingFaceEmbeddings()

vector_store=Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    collection_name="my_collection"   
)

# INITIALIZE RETRIEVER
multiQuery_retriever=MultiQueryRetriever.from_llm(
    # initializes which retriever will retrieve from multiple generated query
    retriever=vector_store.as_retriever(search_kwargs={'k':3}),
    llm=model  # model which generated multiple queries

)

query = "How do computers understand and learn from data?"

multi_query_result=multiQuery_retriever.invoke(query)

for i, doc in enumerate(multi_query_result):
    print(f"{i+1}, {doc.page_content}")
