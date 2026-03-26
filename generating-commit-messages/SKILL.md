---
name: generating-commit-messages
description: Analyzes staged git changes to generate conventional commit messages and execute commits. Use this skill when the user asks to write a commit message, commit changes, or summarize staged files.
---

# Git Commit Generation Protocol

This skill instructs the agent on how to analyze code changes, suggest conventional commit messages, and safely execute the commit.

## Execution Workflow

Follow this decision tree strictly:

### Step 1: Pre-Execution Checks & Context
1. **Verify Git Repo:** Run `git rev-parse --is-inside-work-tree` to ensure you are in a git repository. If not, inform the user and stop.
2. **Check Staged Changes:** Run `git diff --staged` to read the changes. Rely on the IDE's built-in context management if the output is large.
   - *Self-Correction:* If the output is empty, run `git status`. Inform the user about unstaged/untracked files and **ask** if you should stage them (e.g., via `git add .`) before proceeding. Wait for their answer.

### Step 2: Analyze & Categorize
Analyze the "what" and "why" of the staged changes.
Categorize the primary type according to Conventional Commits:
- `feat` (new feature), `fix` (bug fix), `docs` (documentation), `style` (formatting), `refactor` (restructuring), `perf` (performance), `test` (tests), `build` (build system), `ci` (CI configs), `chore` (maintenance).
- Identify the logical `scope` (e.g., component or module name).

### Step 3: Generate Options
Generate exactly **3 distinct options** for the commit message.
- Format: `<type>(<scope>): <description>`
- Rule: Keep the description concise and the entire first line under 72 characters.
- If the change is complex, add a brief bullet point below the option explaining *why* this type/scope was chosen.
- *Reference:* See `examples/example-output.md` for the expected formatting.

### Step 4: Human-in-the-Loop (HITL) & Execution
1. Present the 3 options clearly to the user.
2. **Action Prompt:** Ask the user: "Which option do you prefer (1, 2, or 3)? Or would you like me to adjust one? Once you choose, I can execute the commit for you."
3. Once the user selects an option, run the exact command: `git commit -m "<selected-message>"` and report success.