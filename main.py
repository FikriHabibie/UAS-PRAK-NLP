import os
from typing import TypedDict

from dotenv import load_dotenv

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from pydantic import BaseModel

# LangChain
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

# LangGraph
from langgraph.graph import StateGraph, END

load_dotenv()

app = FastAPI(title="Campus Information Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================================
# KOBO LLM CONFIG
# =====================================================

llm = ChatOpenAI(
    api_key=os.getenv("KOBOILLM_API_KEY"),
    base_url=os.getenv(
        "KOBOILLM_BASE_URL",
        "https://api.koboillm.com/v1"
    ),
    model=os.getenv(
        "KOBOILLM_MODEL",
        "gemini/gemini-2.5-flash"
    ),
    temperature=0.3
)

# =====================================================
# LANGCHAIN PROMPT
# =====================================================

assistant_prompt = ChatPromptTemplate.from_template("""
Kamu adalah "Campus Information Assistant".

Tugasmu membantu mahasiswa mendapatkan informasi akademik kampus.

Topik yang dapat dibantu:

- KRS
- UKT
- Beasiswa
- MBKM
- Jadwal akademik
- Wisuda
- Cuti akademik
- Perpustakaan

Jawablah menggunakan bahasa Indonesia yang sopan, jelas, singkat, dan mudah dipahami.

Jika informasi tidak diketahui, sarankan pengguna untuk menghubungi bagian akademik kampus.

Pertanyaan pengguna:

{question}
""")

answer_chain = assistant_prompt | llm

# =====================================================
# LANGGRAPH
# =====================================================

class AgentState(TypedDict):
    question: str
    category: str
    answer: str


def classifier_node(state: AgentState):

    question = state["question"].lower()

    if "krs" in question:
        category = "KRS"

    elif "ukt" in question or "biaya" in question:
        category = "UKT"

    elif "beasiswa" in question:
        category = "BEASISWA"

    elif "mbkm" in question:
        category = "MBKM"

    elif "cuti" in question:
        category = "CUTI"

    elif "wisuda" in question:
        category = "WISUDA"

    else:
        category = "UMUM"

    return {
        "category": category
    }


def answer_node(state: AgentState):

    response = answer_chain.invoke({
        "question": state["question"]
    })

    return {
        "answer": response.content
    }


def validator_node(state: AgentState):

    if len(state["answer"]) < 5:
        return {
            "answer": "Maaf, saya belum dapat memahami pertanyaan Anda. Silakan coba tuliskan kembali dengan lebih jelas."
        }

    return {
        "answer": state["answer"]
    }


workflow = StateGraph(AgentState)

workflow.add_node("classifier", classifier_node)
workflow.add_node("answer", answer_node)
workflow.add_node("validator", validator_node)

workflow.set_entry_point("classifier")

workflow.add_edge("classifier", "answer")
workflow.add_edge("answer", "validator")
workflow.add_edge("validator", END)

graph = workflow.compile()

# =====================================================
# FASTAPI
# =====================================================

class ChatRequest(BaseModel):
    message: str


@app.get("/")
async def home():
    return FileResponse("index.html")


app.mount(
    "/static",
    StaticFiles(directory="."),
    name="static"
)


@app.post("/api/chat")
async def chat(request: ChatRequest):

    try:

        result = graph.invoke({
            "question": request.message
        })

        return {
            "status": "success",
            "category": result["category"],
            "answer": result["answer"]
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )