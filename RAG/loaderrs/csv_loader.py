from langchain_community.document_loaders import CSVLoader


loader=CSVLoader(file_path='example.csv')

docs=loader.load()

print(docs)