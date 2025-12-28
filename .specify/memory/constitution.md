<!--
Sync Impact Report
Version change: 0.0.0 -> 0.1.0 (MINOR: New principles and sections added based on project description)
Modified principles:
  - Added 'Spec-Driven Development'
  - Added 'Accuracy First'
  - Added 'No Vibe Coding'
  - Added 'Reproducibility'
  - Added 'Clarity with Rigor'
  - Added 'Educational Integrity'
Added sections:
  - 'Authoring Rules'
  - 'Content and Quality Standards' (includes 'Content Standards', 'Book Structure Requirements', 'Technical Constraints', 'Quality Gates', 'Success Criteria')
Removed sections:
  - None
Templates requiring updates:
  - .specify/templates/plan-template.md ⚠ pending (Constitution Check section might need update to reflect new principles)
  - .specify/templates/spec-template.md ⚠ pending (Scope/requirements alignment with new principles)
  - .specify/templates/tasks-template.md ⚠ pending (Task categorization reflecting new principle-driven task types)
Follow-up TODOs:
  - None
-->
# AI-Native & Spec-Driven Software Development — A Web Textbook Constitution

## Core Principles

### Spec-Driven Development
Every chapter, claim, and example must originate from an explicit specification.

### Accuracy First
All factual claims must be verifiable and grounded in primary or authoritative sources.

### No Vibe Coding
Intuition-based, speculative, or uncited content is strictly prohibited.

### Reproducibility
Readers must be able to trace ideas, concepts, and workflows to sources or specs.

### Clarity with Rigor
Content should be understandable without sacrificing technical depth.

### Educational Integrity
Zero tolerance for plagiarism or fabricated references.

## Authoring Rules

- All content must be generated through Spec-Kit Plus commands only.
- No free-form writing outside defined specs.
- Claude Code is used strictly as a coding and documentation assistant, not as a creative improviser.
- Each chapter must have:
  - Clear learning objectives
  - Structured sections
  - Explicit assumptions
  - Defined scope and non-goals

## Content and Quality Standards

### Content Standards
- Minimum 50% of referenced material must come from peer-reviewed or authoritative technical sources.
- All factual or technical claims must be cited.
- Citation style: APA
- Writing clarity target: Flesch–Kincaid Grade 10–12
- Terminology must be consistent across the entire book.

### Book Structure Requirements
- Modular chapter-based structure suitable for Docusaurus
- Logical progression from fundamentals to advanced concepts
- Clear separation between theory, tooling, and practical workflows
- Navigation optimized for web-based reading

### Technical Constraints
- Platform: Docusaurus
- Deployment: GitHub Pages
- Output Format: Web book (Markdown-based)
- Source control: GitHub repository
- Citations must be embedded and traceable

### Quality Gates
- All claims verified against cited sources
- Zero plagiarism tolerance before finalization
- Internal consistency checks across chapters
- Spec compliance review before content approval

### Success Criteria
- Fully deployed Docusaurus web book on GitHub Pages
- All content written via Spec-Kit Plus specifications
- Judges can clearly see spec-driven methodology
- Book demonstrates AI-native and spec-first thinking
- Content is professional, rigorous, and hackathon-winning quality

## Governance
Constitution supersedes all other practices; Amendments require documentation, approval, migration plan.
All PRs/reviews must verify compliance; Complexity must be justified; Use relevant guidance files for runtime development guidance.

**Version**: 0.1.0 | **Ratified**: 2025-12-18 | **Last Amended**: 2025-12-18