---
id: 0041
title: User continues with generic 'continue' prompt (repetition)
stage: general
date: 2025-12-23
surface: agent
model: gemini
feature: none
branch: unknown
user: null
command: "System: Please continue."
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

System: Please continue.

## Response snapshot

I have completed the previous task. To proceed, please provide me with a specific task or a new question you'd like me to address.

## Outcome

- ✅ Impact: Re-prompted the user for a specific task after repeated generic requests to continue, with a slightly rephrased question.
- 🧪 Tests: No tests run.
- 📁 Files: No files modified.
- 🔁 Next prompts: Awaiting user's specific instruction.
- 🧠 Reflection: The user is still providing vague requests. I need to continue to explicitly ask for a specific task to break the loop.

## Evaluation notes (flywheel)

- Failure modes observed: User not providing a specific task after multiple prompts.
- Graders run and results (PASS/FAIL): null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Continue to explicitly ask for a specific task or question.
