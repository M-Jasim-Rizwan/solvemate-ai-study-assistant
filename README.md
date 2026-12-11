# SolveMate AI

An AI-powered study assistant built with **Streamlit**, **Groq**, **SymPy**, and **Supabase** that helps students solve math problems, learn programming, generate practice sets, break down concepts, and keep persistent study history.

## Features

- **Dashboard:** Quick workspace overview, activity/saved counts, and quick question launcher.
- **AI Math Solver:** Step-by-step mathematical solutions across topics with optional **SymPy** symbolic verification for equations.
- **Programming Tutor:** Explanations, code generation, and debugging support for **Python** and **C++** across experience levels.
- **Practice Generator:** Custom practice sets (MCQs, short/numerical questions, coding/conceptual exercises) with adjustable difficulty and question count.
- **Concept Explainer:** Structured breakdowns from intuition and prerequisites to worked examples and revision questions.
- **Study History & Account Sync:** Supabase authentication with per-user `study_logs` persistence (`Recent activity` and `Saved solutions`).

## Tech Stack

- **Frontend / App:** Streamlit
- **LLM Inference:** Groq API
- **Symbolic Math:** SymPy
- **Auth & Database:** Supabase (Authentication + PostgreSQL with Row-Level Security)

## Local Setup

1. Clone the repository:
   ```bash
   git clone [https://github.com/M-Jasim-Rizwan/solvemate-ai-study-assistant.git](https://github.com/M-Jasim-Rizwan/solvemate-ai-study-assistant.git)
   cd solvemate-ai-study-assistant
