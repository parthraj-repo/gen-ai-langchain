from langchain_text_splitters import CharacterTextSplitter

text="""
Artificial intelligence is transforming the world.
Machine learning helps computers learn from data.
Deep learning uses neural networks to solve complex problems.
Natural language processing allows computers to understand human language.
"""

splitter = CharacterTextSplitter(
    separator='',
    chunk_size=20,
    chunk_overlap=50
)

result=splitter.split_text(text=text)

print(result)