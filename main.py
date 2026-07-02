from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

from sentence_transformers import SentenceTransformer
from db import supabase

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

prompt = PromptTemplate(
    template="""
You are a helpful PartsMitra assistant.

Answer ONLY using the provided context.

If the answer is not present, reply:
"I couldn't find the answer in the provided PDF."

Context:
{context}

Question:
{question}
""",
    input_variables=["context", "question"]
)

chain = prompt | llm | StrOutputParser()


def get_answer(question):

    query_embedding = embedding_model.encode(question).tolist()

    result = supabase.rpc(
        "match_documents",
        {
            "query_embedding": query_embedding,
            "match_count": 5
        }
    ).execute()

    context = "\n".join(
        row["content"] for row in result.data
    )

    answer = chain.invoke({
        "context": context,
        "question": question
    })

    return answer