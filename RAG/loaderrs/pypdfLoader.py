from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

llm=HuggingFaceEndpoint(repo_id='',task="")

model=ChatHuggingFace(llm)

prompt=PromptTemplate(
    template='give us the summaary of the poem  \n {poem}',
    input_variables=['poem']
)

loader=PyPDFLoader(file_path='example.pdf')

docs=loader.load()

parser=StrOutputParser()

chain= prompt | model | parser

chain.invoke({'poem': docs[0].page_content})