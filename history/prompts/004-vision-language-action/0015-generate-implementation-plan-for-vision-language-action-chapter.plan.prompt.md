--- 
ID: 0015
TITLE: Generate implementation plan for Vision-Language-Action chapter
STAGE: plan
DATE_ISO: 2025-12-20
SURFACE: agent
MODEL: gemini-1.5-flash
FEATURE: 004-vision-language-action
BRANCH: 004-vision-language-action
USER: humanoid-robot-book
COMMAND: /sp.plan ID: 004 TITLE: Vision-Language-Action Plan FEATURE: 004-vision-language-action DESCRIPTION: |   This plan breaks down Chapter 4 into modules and key learning objectives:   - Module 4.1: Voice-to-Action with OpenAI Whisper   - Module 4.2: Cognitive Planning with LLMs for ROS 2 Actions   - Module 4.3: Multi-modal Perception: Speech, Vision, Gesture   - Module 4.4: Capstone Project: Autonomous Humanoid executes commands via VLA OBJECTIVES: |   - Implement voice command recognition and translation to robot actions   - Demonstrate multi-modal perception handling   - Complete a capstone simulation demonstrating VLA integration CONSTRAINTS: |   - Simulated humanoid environment only   - No real-world robot deployment in this plan   - Maximum plan word count: 2000 words STAGE: plan DATE_ISO: 2025-12-20continuehi
LABELS: ["plan", "vla", "docusaurus"]
LINKS: 
  SPEC: specs/004-vision-language-action/spec.md
  TICKET: null
  ADR: null
  PR: null
FILES_YAML: 
  - specs/004-vision-language-action/plan.md
  - specs/004-vision-language-action/research.md
  - specs/004-vision-language-action/data-model.md
  - specs/004-vision-language-action/quickstart.md
  - GEMINI.md
TESTS_YAML: []
PROMPT_TEXT: | 
  ---
  description: Execute the implementation planning workflow using the plan template to generate design artifacts.
  handoffs: 
    - label: Create Tasks
      agent: sp.tasks
      prompt: Break the plan into tasks
      send: true
    - label: Create Checklist
      agent: sp.checklist
      prompt: Create a checklist for the following domain...
  ---

  ## User Input

  ```text
  $ARGUMENTS
  ```

  You **MUST** consider the user input before proceeding (if not empty).

  ## Outline

  1. **Setup**: Run `.specify/scripts/powershell/setup-plan.ps1 -Json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

  2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

  3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
    - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
    - Fill Constitution Check section from constitution
    - Evaluate gates (ERROR if violations unjustified)
    - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
    - Phase 1: Generate data-model.md, contracts/, quickstart.md
    - Phase 1: Update agent context by running the agent script
    - Re-evaluate Constitution Check post-design

  4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

  ## Phases

  ### Phase 0: Outline & Research

  1. **Extract unknowns from Technical Context** above:
    - For each NEEDS CLARIFICATION → research task
    - For each dependency → best practices task
    - For each integration → patterns task

  2. **Generate and dispatch research agents**:

    ```text
    For each unknown in Technical Context:
      Task: "Research {unknown} for {feature context}"
    For each technology choice:
      Task: "Find best practices for {tech} in {domain}"
    ```

  3. **Consolidate findings** in `research.md` using format:
    - Decision: [what was chosen]
    - Rationale: [why chosen]
    - Alternatives considered: [what else evaluated]

  **Output**: research.md with all NEEDS CLARIFICATION resolved

  ### Phase 1: Design & Contracts

  **Prerequisites:** `research.md` complete

  1. **Extract entities from feature spec** → `data-model.md`:
    - Entity name, fields, relationships
    - Validation rules from requirements
    - State transitions if applicable

  2. **Generate API contracts** from functional requirements:
    - For each user action → endpoint
    - Use standard REST/GraphQL patterns
    - Output OpenAPI/GraphQL schema to `/contracts/`

  3. **Agent context update**:
    - Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType gemini`
    - These scripts detect which AI agent is in use
    - Update the appropriate agent-specific context file
    - Add only new technology from current plan
    - Preserve manual additions between markers

  **Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

  ## Key rules

  - Use absolute paths
  - ERROR on gate failures or unresolved clarifications

  ---

  As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

  1) Determine Stage
    - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

  2) Generate Title and Determine Routing:
    - Generate Title: 3–7 words (slug for filename)
    - Route is automatically determined by stage:
      - `constitution` → `history/prompts/constitution/`
      - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
      - `general` → `history/prompts/general/`

  3) Create and Fill PHR (Shell first; fallback agent‑native)
    - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
    - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
    - If the script fails:
      - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
      - Allocate an ID; compute the output path based on stage from step 2; write the file
      - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

  4) Validate + report
    - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
    - On failure: warn, don't block. Skip only for `/sp.phr`.


  /sp.plan ID: 004
  TITLE: Vision-Language-Action Plan
  FEATURE: 004-vision-language-action
  DESCRIPTION: |
    This plan breaks down Chapter 4 into modules and key learning objectives:
    - Module 4.1: Voice-to-Action with OpenAI Whisper
    - Module 4.2: Cognitive Planning with LLMs for ROS 2 Actions
    - Module 4.3: Multi-modal Perception: Speech, Vision, Gesture
    - Module 4.4: Capstone Project: Autonomous Humanoid executes commands via VLA
  OBJECTIVES: |
    - Implement voice command recognition and translation to robot actions
    - Demonstrate multi-modal perception handling
    - Complete a capstone simulation demonstrating VLA integration
  CONSTRAINTS: |
    - Simulated humanoid environment only
    - No real-world robot deployment in this plan
    - Maximum plan word count: 2000 words
  STAGE: plan
  DATE_ISO: 2025-12-20continuehi
RESPONSE_TEXT: | 
  The implementation plan for the "Vision-Language-Action in Humanoid Robotics" chapter has been successfully generated.

  **Report:**
  *   **Branch Name:** `004-vision-language-action`
  *   **IMPL_PLAN Path:** `specs/004-vision-language-action/plan.md`
  *   **Generated Artifacts:**
      *   `specs/004-vision-language-action/research.md`
      *   `specs/004-vision-language-action/data-model.md`
      *   `specs/004-vision-language-action/quickstart.md`
      *   `GEMINI.md` (updated agent context)
  *   **Readiness:** The plan is ready for task breakdown (e.g., by running `/sp.tasks`).
---
