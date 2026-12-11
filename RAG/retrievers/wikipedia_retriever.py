from langchain_community.retrievers import WikipediaRetriever

retriever=WikipediaRetriever(
    top_k_results=2,
    lang='en'
)

query= "the geopolytical history of india and pakistan"

# GET RELEVANT WIKIPEDIA DOCS
docs=retriever.invoke(query)

# PRINT RELEVANT DOCS
for i, doc in enumerate(docs):
    print(doc.page_content)