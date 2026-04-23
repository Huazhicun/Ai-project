# Mini Agent System — Support Ticket Triage

## Overview

This project is an automated pipeline built using LangGraph.

It processes customer support tickets using LLM:

1. Load tickets from CSV
2. Classify department and urgency
3. Summarize issue and sentiment
4. Generate reply for critical tickets

## Features

* 4-node LangGraph pipeline
* Multiple LLM calls
* Pydantic structured outputs
* Automatic reply generation
* LangSmith tracing

## Tech Stack

* Python
* LangGraph
* OpenAI API
* Pydantic

## How to Run

1. Install dependencies
2. Set API key
3. Run:
   python main.py

## Output

Each ticket includes:

* department
* urgency
* summary
* sentiment
* suggested action
* auto reply (if critical)

## Author

Student AI Assignment
