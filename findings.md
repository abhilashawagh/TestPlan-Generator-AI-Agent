# Findings

## Research
- To be updated.

## Discoveries
- **North Star:** An intelligent Test Plan AI Agent with a UI that fetches Jira ticket details, uses an LLM (Ollama - local/cloud), and generates a Test Plan based on a provided `testplan.pdf` template.
- **Integrations:** Jira API (via user-provided API key/email/domain) and Ollama/LLM API.
- **Source of Truth:** Jira for requirements/ticket data. The `testplan.pdf` file serves as the template structure.
- **Delivery Payload:** The final test plan is generated and presented to the user (likely Markdown format to be shown in UI or downloaded).
- **Behavioral Rules:** The system must support both local and cloud execution environments for the LLM.

## Constraints
- **Strict Rule:** Code scripts are forbidden in `tools/` until Discovery Questions are answered, Data Schema is defined in `gemini.md`, and `task_plan.md` has an approved Blueprint.
- Prioritize reliability over speed and never guess at business logic.
- Operate within the A.N.T. 3-layer architecture (Architecture, Navigation, Tools).
