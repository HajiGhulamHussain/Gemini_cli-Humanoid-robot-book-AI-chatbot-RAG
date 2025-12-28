---
id: 0025
title: User confirms needing assistance repeatedly
stage: general
date: 2025-12-23
surface: agent
model: gemini
feature: none
branch: unknown
user: null
command: yes
labels: ["clarification", "repetition"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
tests:

---

## Prompt

yes

## Response snapshot

Hello! Please provide me with a specific task or question you need help with.

## Outcome

- ✅ Impact: Attempted to guide the user to provide a specific task.
- 🧪 Tests: No tests run.
- 📁 Files: No files modified.
- 🔁 Next prompts: Awaiting user's specific request.
- 🧠 Reflection: The user is stuck in a loop of saying 'yes'. I need to be more explicit in asking for a task.

## Evaluation notes (flywheel)

- Failure modes observed: User not providing a specific task after multiple prompts.
- Graders run and results (PASS/FAIL): null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Explicitly ask for a task/question.
