## python function --> runnable

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.runnables import RunnableLambda,RunnableParallel,RunnablePassthrough,RunnableSequence
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm =HuggingFaceEndpoint(repo_id='', task='')

model=ChatHuggingFace(llm)

def word_counter(text):
    return  len(text.split())

runnable_word_counter=RunnableLambda(word_counter)

prompt1=PromptTemplate(
    template='write a joke about {topic}',
    input_variables=['topic']
)

parser=StrOutputParser()
joke_gen_chain=RunnableSequence(prompt1, model, parser)






