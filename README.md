# Multi-Agent AI Research System

A production-style **multi-agent AI research workflow** built with **Python** and **Streamlit**, where specialized agents collaborate to **search**, **read**, **write**, and **critique** research on any topic.  
The system is designed to demonstrate **agent orchestration**, **LLM-based task decomposition**, **tool usage**, and **modular AI application design** in a clean, extensible way.

---

## 🚀 Overview

This project simulates a **collaborative AI research team** using multiple specialized agents instead of a single monolithic prompt.  
Each agent has a focused responsibility in the workflow:

- **Search Agent** → finds relevant information and sources for the research topic
- **Reader / Scraper Agent** → extracts deeper context from source content
- **Writer Agent** → synthesizes gathered information into a structured report
- **Critic Agent** → reviews the report, identifies weaknesses, and improves quality

The final result is a **research-style report** generated through a multi-step, multi-agent pipeline rather than a single-pass LLM call.

This repository is useful as:
- an **AI/LLM portfolio project**
- a **multi-agent system demo**
- a **research assistant prototype**
- a foundation for **agentic workflow systems**
- a reference implementation for **tool-augmented LLM applications**

---

# ✨ Key Features

- **Multi-agent architecture** with clear separation of responsibilities
- **Research workflow orchestration** from query to final report
- **Web search + content extraction** pipeline for gathering context
- **Writer + Critic collaboration loop** for improved output quality
- **Streamlit UI** for topic input and interactive execution
- **Modular codebase** that separates UI, agents, tools, and orchestration logic
- **Extensible design** for adding memory, citations, additional tools, or more agents
- **Portfolio-ready AI application structure** suitable for showcasing GenAI / LLM engineering skills

---

# 🧠 Problem This Project Solves

Traditional single-prompt AI systems often struggle with:
- weak factual grounding
- poor research depth
- lack of role specialization
- low-quality synthesis for complex topics
- no structured review process

This project addresses those limitations by introducing **agent specialization**.  
Instead of asking one model to do everything, the system breaks the task into smaller, purpose-built stages:

1. **Find relevant information**
2. **Extract and read source content**
3. **Draft a report**
4. **Critique and refine the report**

This leads to a more structured and scalable approach for building **AI research assistants** and **agentic workflows**.

---

# 🏗️ Architecture

The system follows a **pipeline-based multi-agent architecture**.

## High-Level Flow

```text
User Topic
   │
   ▼
Search Agent
   │
   ▼
Reader / Scraper Agent
   │
   ▼
Writer Agent
   │
   ▼
Critic Agent
   │
   ▼
Final Research Report
