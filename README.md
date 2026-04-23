Mini Agent System — Support Ticket Triage
Overview
This project is an automated pipeline built using LangGraph.

It processes customer support tickets using LLM:

Load tickets from CSV
Classify department and urgency
Summarize issue and sentiment
Generate reply for critical tickets
Features
4-node LangGraph pipeline
Multiple LLM calls
Pydantic structured outputs
Automatic reply generation
LangSmith tracing
Tech Stack
Python
LangGraph
OpenAI API
Pydantic
How to Run
Install dependencies
Set API key
Run: python main.py
Output
Each ticket includes:

department
urgency
summary
sentiment
suggested action
auto reply (if critical)
Author
Student AI Assignment
