from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough

load_dotenv()
llm=HuggingFaceEndpoint(repo_id='',task='')

model=ChatHuggingFace(llm)

prompt1=PromptTemplate(
    template='write a joke about {topic}',
    input_variables=['topic']
)

prompt2=PromptTemplate(
    template='explain the foloowing joke - {text}',
    input_variables=['text']
)

parser=StrOutputParser()


joke_gen_chain=RunnableSequence(prompt1, model, parser)

parallel_chain=RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation': RunnableSequence(prompt2, model, parser)
})


final_chain=RunnableSequence(joke_gen_chain, parallel_chain)

final_chain.invoke({'topic': 'AI'})