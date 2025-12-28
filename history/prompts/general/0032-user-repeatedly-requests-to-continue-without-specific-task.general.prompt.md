---
id: 0032
title: User repeatedly requests to continue without specific task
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

Hello! I've completed the last task. Please tell me what specific task or question you would like me to work on now.

## Outcome

- ✅ Impact: Re-prompted the user for a specific task after a repeated generic request to continue.
- 🧪 Tests: No tests run.
- 📁 Files: No files modified.
- 🔁 Next prompts: Awaiting user's specific instruction.
- 🧠 Reflection: User is still providing vague requests. I need to continue to explicitly ask for a specific task to break the loop.

## Evaluation notes (flywheel)

- Failure modes observed: User not providing a specific task after multiple prompts.
- Graders run and results (PASS/FAIL): null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Continue to explicitly ask for a specific task or question.
