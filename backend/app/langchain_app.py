import os
from typing import List

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores.weaviate import Weaviate
from langchain.prompts import ChatPromptTemplate
from langchain.schema import HumanMessage

from .models import QueryResult
from .weaviate_client import weav_client, ensure_schema


def _get_vectorstore() -> Weaviate:
    ensure_schema()
    client = weav_client()
    if client is None:
        raise RuntimeError("Missing WEAVIATE_URL or client init failed")
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("Missing OPENAI_API_KEY")
    embeddings = OpenAIEmbeddings(openai_api_key=api_key)
    return Weaviate(client, index_name="AirportDoc", text_key="text", embedding=embeddings)


def natural_language_query(question: str) -> List[QueryResult]:
    # Early diagnostics for clearer feedback
    if not os.getenv("WEAVIATE_URL"):
        return [QueryResult(type="info", summary="Vector search not configured: WEAVIATE_URL is missing.")]
    if not os.getenv("OPENAI_API_KEY"):
        return [QueryResult(type="info", summary="Vector search not configured: OPENAI_API_KEY is missing.")]

    try:
        vs = _get_vectorstore()
    except Exception as e:
        return [QueryResult(type="info", summary=f"Vector search unavailable: {str(e)}")]

    retriever = vs.as_retriever(search_kwargs={"k": 5})
    docs = []
    try:
        docs = retriever.get_relevant_documents(question)
    except Exception as e:
        return [QueryResult(type="info", summary=f"Vector retrieval failed: {str(e)}")]

    context = "\n\n".join([d.page_content for d in docs])
    if not context:
        return [QueryResult(type="info", summary="No indexed documents found. Seed data first, then try again.")]
    system_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an assistant for airport operations. Answer succinctly using the provided context."),
        ("human", "Question: {question}\n\nContext:\n{context}")
    ])

    llm = ChatOpenAI(openai_api_key=os.getenv("OPENAI_API_KEY"), temperature=0)
    prompt = system_prompt.format_messages(question=question, context=context)
    answer = llm(prompt).content

    results: List[QueryResult] = [QueryResult(type="answer", summary=answer)]
    for d in docs:
        score = d.metadata.get("score") if isinstance(d.metadata, dict) else None
        results.append(QueryResult(type="source", id=d.metadata.get("id") if isinstance(d.metadata, dict) else None, summary=d.page_content[:200], score=score))
    return results


