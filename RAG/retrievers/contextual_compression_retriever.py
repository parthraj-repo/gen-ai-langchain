from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings, HuggingFaceEndpoint,ChatHuggingFace
from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import LLMChainExtractor
from langchain_core.documents import Document

# Recreate the document objects from the previous data
docs = [
    Document(page_content=(
        """The Grand Canyon is one of the most visited natural wonders in the world.
        Photosynthesis is the process by which green plants convert sunlight into energy.
        Millions of tourists travel to see it every year. The rocks date back millions of years."""
    ), metadata={"source": "Doc1"}),

    Document(page_content=(
        """In medieval Europe, castles were built primarily for defense.
        The chlorophyll in plant cells captures sunlight during photosynthesis.
        Knights wore armor made of metal. Siege weapons were often used to breach castle walls."""
    ), metadata={"source": "Doc2"}),

    Document(page_content=(
        """Basketball was invented by Dr. James Naismith in the late 19th century.
        It was originally played with a soccer ball and peach baskets. NBA is now a global league."""
    ), metadata={"source": "Doc3"}),

    Document(page_content=(
        """The history of cinema began in the late 1800s. Silent films were the earliest form.
        Thomas Edison was among the pioneers. Photosynthesis does not occur in animal cells."""
    ), metadata={"source": "Doc4"})
]

embeddings=HuggingFaceEmbeddings()

vector_store=Chroma.from_documents(documents=docs,embedding=embeddings)
base_retriever=vector_store.as_retriever(search_kwargs={'k':2})

llm=HuggingFaceEndpoint()
model=ChatHuggingFace(llm)
base_compressor=LLMChainExtractor.from_llm(model)

retriever=ContextualCompressionRetriever(
    base_compressor=base_compressor,base_retriever=base_retriever
)

query="what is photosyntesesi?"

compresses_result=retriever.invoke(query)

for i, doc in enumerate(compresses_result):
    print(i+1, doc)