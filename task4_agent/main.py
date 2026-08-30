from fastapi import FastAPI
from agent import agent

app = FastAPI()

def build_decomposition(question):
    q = question.lower()

    if "product" in q:
        table = "products"
    elif "customer" in q:
        table = "customers"
    elif "order" in q:
        table = "orders"
    elif "payment" in q:
        table = "payments"
    elif "employee" in q:
        table = "employees"
    elif "office" in q:
        table = "offices"
    elif "product line" in q:
        table = "productlines"
    else:
        table = "products"

    return {
        "intent": "auto",
        "tables": [table],
        "columns": ["*"],
        "filters": [],
        "joins": []
    }

@app.post("/agent/sql")
def run_agent(payload: dict):
    question = payload["question"]
    decomposition = build_decomposition(question)
    return agent(question, decomposition)
