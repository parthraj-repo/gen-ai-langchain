from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence, RunnableParallel

load_dotenv()
llm=HuggingFaceEndpoint(repo_id='',task='')

model=ChatHuggingFace(llm)

prompt1=PromptTemplate(
    template='generate a tweet about {topic}',
    input_variables=['topic']
)

prompt2=PromptTemplate(
    template='generate a linkedin post about {topic}',
    input_variables=['topic']
)

parser=StrOutputParser()

parallel_chain=RunnableParallel(
    {
        'tweet': RunnableSequence(prompt1,model,parser),
        'post': RunnableSequence(prompt2, model, parser)
    }
)

print(parallel_chain.invoke({'topic': 'AI'}))
