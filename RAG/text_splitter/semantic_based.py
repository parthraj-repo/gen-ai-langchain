from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings=HuggingFaceEmbeddings(
    model_name='',
    model_kwargs={},
    encode_kwargs={}
)
splitter=SemanticChunker(
    embeddings=embeddings,
    breakpoint_threshold_type='standard_deviation',
    breakpoint_threshold_amount=1
)

sample="""
---------------example-------
"""

docs=splitter.create_documents([sample])

print(docs)