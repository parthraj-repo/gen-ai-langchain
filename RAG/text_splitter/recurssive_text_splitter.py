from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
Python is a programming language. It is easy to learn.

Machine Learning uses data to train models. Deep Learning uses neural networks.

LangChain helps developers build applications using Large Language Models.
"""

splitter=RecursiveCharacterTextSplitter(
    chunk_size=45,
    chunk_overlap=8
)

chunks=splitter.split_text(text=text)

print(len(chunks))
print(chunks)
