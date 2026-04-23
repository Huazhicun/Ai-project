from langgraph.graph import StateGraph
from pydantic import BaseModel
import pandas as pd
from models import TicketCategory, TicketSummary, TicketReply
from prompts import CLASSIFY_PROMPT, SUMMARY_PROMPT, REPLY_PROMPT





from langsmith import traceable




import os


from langchain_xai import ChatXAI



llm = ChatXAI(
    xai_api_key="xai-u1lDrBfkYhh7XeQNaVNCAkqLUSvJ0EPI9OS5kfhFrEyq5Ho3LKFmr95cHJk3rRP3xqmCFnigkdoTw2k5",
    model="grok-4.20-reasoning"   
)


class GraphState(BaseModel):
    tickets: list = []
    results: list = []


def load_tickets(state):
    df = pd.read_csv("D:/code2/Ai project4/tickets.csv")
    return {"tickets": df.to_dict(orient="records")}


@traceable(name="LLM Classify")
def classify_ticket(state):
    results = []

    for t in state.tickets:
        structured_llm = llm.with_structured_output(TicketCategory)

        res = structured_llm.invoke(
            CLASSIFY_PROMPT.format(
                subject=t["subject"],
                body=t["body"]
            )
        )

        t.update(res.dict())
        results.append(t)

    return {"results": results}


@traceable(name="LLM Summary")
def summarize_ticket(state):
    final = []

    for t in state.results:
        structured_llm = llm.with_structured_output(TicketSummary)

        res = structured_llm.invoke(
            SUMMARY_PROMPT.format(
                subject=t["subject"],
                body=t["body"]
            )
        )

        t.update(res.dict())
        final.append(t)

    return {"results": final}


@traceable(name="LLM Reply")
def reply_ticket(state):
    final = []

    for t in state["results"]:
        if t["urgency"] == "Critical":
            structured_llm = llm.with_structured_output(TicketReply)

            res = structured_llm.invoke(
                REPLY_PROMPT.format(
                    subject=t["subject"],
                    body=t["body"]
                )
            )

            t["auto_reply"] = res.reply

        final.append(t)

    return {"results": final}


def build_graph():
    graph = StateGraph(GraphState)

    graph.add_node("load", load_tickets)
    graph.add_node("classify", classify_ticket)
    graph.add_node("summarize", summarize_ticket)
    graph.add_node("reply", reply_ticket)

    graph.set_entry_point("load")

    graph.add_edge("load", "classify")
    graph.add_edge("classify", "summarize")
    graph.add_edge("summarize", "reply")

    return graph.compile()