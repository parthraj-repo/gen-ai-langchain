from langchain_text_splitters import RecursiveCharacterTextSplitter

text= """
class student:
    def __init__(self, anme, age, grade):
        self.name=name
        self.age=age
        self.grade=grade # grade is a float 

    def get_details(self):
        return self.name

    def is_passing(self):
        return self.grade .= 6.0

"""

splitter=RecursiveCharacterTextSplitter.from_language(
    language='python',
    chunk_size=50,
    chunk_overlap=20
)

chunks=splitter.split_text(text=text)
print(chunks[0])  # print individual chunk 

print(chunks)  # print all chunks