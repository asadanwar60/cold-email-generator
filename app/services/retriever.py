from app.services.vector_store import vectorstore


retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)


def retrieve_portfolio(query: str):
    return retriever.invoke(query)