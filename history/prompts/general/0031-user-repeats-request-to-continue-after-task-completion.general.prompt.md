---
id: 0031
title: User repeats request to continue after task completion
stage: general
date: 2025-12-23
surface: agent
model: gemini
feature: none
branch: unknown
user: null
command: continuehi
labels: ["clarification", "task-management", "repetition"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
tests:

---

## Prompt

continuehi

## Response snapshot

I have completed the previous task. What specific task or question can I help you with right now?

## Outcome

- ✅ Impact: Re-prompted the user for a specific task after a repeated generic request to continue.
- 🧪 Tests: No tests run.
- 📁 Files: No files modified.
- 🔁 Next prompts: Awaiting user's specific instruction.
- 🧠 Reflection: User is still stuck in a loop of vague requests. I need to continue to explicitly ask for a specific task.

## Evaluation notes (flywheel)

- Failure modes observed: User not providing a specific task after multiple prompts.
- Graders run and results (PASS/FAIL): null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Continue to explicitly ask for a specific task or question.
