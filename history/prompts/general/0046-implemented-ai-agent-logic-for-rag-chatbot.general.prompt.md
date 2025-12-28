---
id: 0046
title: Implemented AI Agent Logic for RAG Chatbot
stage: implementation
date: 2025-12-23
surface: agent
model: gemini
feature: rag-chatbot-agent
branch: unknown
user: null
command: "Implement the AI Agent logic.

Tasks:
1. Create app/agents/textbook_agent.py
2. Agent flow:
   - Accept user question
   - Query Qdrant for top-k relevant chunks
   - If no relevant context, refuse politely
   - Else answer using ONLY retrieved context
3. Write strict system prompt enforcing:
   - No outside knowledge
   - Cite chapter names if possible
4. Return answer + sources.hihicontinuehi"
labels: ["ai-agent", "rag", "chatbot", "openai", "qdrant", "system-prompt", "sources"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - app/agents/__init__.py
  - app/agents/textbook_agent.py
tests:
  - Manual execution of `if __name__ == "__main__":` block in `app/agents/textbook_agent.py` for question answering, refusal, and source citation (conceptual test).

---

## Prompt

Implement the AI Agent logic.

Tasks:
1. Create app/agents/textbook_agent.py
2. Agent flow:
   - Accept user question
   - Query Qdrant for top-k relevant chunks
   - If no relevant context, refuse politely
   - Else answer using ONLY retrieved context
3. Write strict system prompt enforcing:
   - No outside knowledge
   - Cite chapter names if possible
4. Return answer + sources.hihicontinuehi

## Response snapshot

I have successfully implemented the AI Agent logic for the RAG chatbot. All specified tasks for this step are complete:

1.  **`app/agents/textbook_agent.py` created.**
2.  **Agent flow implemented**:
    *   Accepts user question and generates embedding.
    *   Queries Qdrant for top-k relevant chunks, filtered by locale.
    *   Refuses politely if no relevant context is found.
    *   Constructs an augmented system prompt with the retrieved context.
    *   Calls OpenAI's Chat Completions API (`gpt-3.5-turbo` by default) to generate an answer.
    *   Extracts and returns the answer along with unique sources (Chapter Title, Source File).
3.  **Strict system prompt written**: Enforces no outside knowledge and mandates citation of chapter titles and source files.
4.  **Returns answer + sources**: The `answer_question` method provides both the generated answer and a list of formatted sources.

`openai` is already listed in `requirements.txt`.

Now that the AI Agent logic is in place, what would you like to work on next to continue with the Phase 2 implementation?

## Outcome

- ✅ Impact: Implemented the core AI agent logic, enabling contextual question answering and source attribution for the RAG chatbot.
- 🧪 Tests: Conceptual testing through manual execution and inspection of `if __name__ == "__main__":` block in `app/agents/textbook_agent.py`.
- 📁 Files: `app/agents/__init__.py` and `app/agents/textbook_agent.py` created.
- 🔁 Next prompts: Awaiting user's next specific instruction for Phase 2 implementation.
- 🧠 Reflection: The agent logic effectively combines embedding, Qdrant retrieval, and LLM orchestration with strict prompt engineering for content adherence and source citation.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
