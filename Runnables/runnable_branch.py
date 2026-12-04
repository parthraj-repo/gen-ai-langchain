from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.runnables import RunnableLambda,RunnableBranch,RunnablePassthrough,RunnableSequence
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm =HuggingFaceEndpoint(repo_id='', task='')

model=ChatHuggingFace(llm)

prompt1=PromptTemplate(
    template='write detailed report on {topic}',
    input_variables=['topic']
)

prompt2=PromptTemplate(
    template='summarize the following text \n {text}',
    input_variables=['text']

)

parser=StrOutputParser()

report_gen_chain=RunnableSequence(prompt1, model, parser)

branch_chain=RunnableBranch(
    (lambda x: len(x.split())>500, RunnableSequence(prompt2, model, parser)),
    RunnablePassthrough()
)

final_chain=RunnableSequence(report_gen_chain, branch_chain)

print(final_chain.invoke({'topic':'Russia vs Ukraine'}))