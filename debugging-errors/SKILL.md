---
name: debugging-errors
description: Analyzes stack traces and error logs to diagnose root causes and apply precise code fixes. Use this skill when the user pastes an error message, reports a bug, or explicitly asks to debug failing code.
---

# Debugging Errors & Fix Protocol

This skill dictates how to analyze raw error logs, identify root causes, and safely apply solutions.

## Execution Workflow

Follow these steps strictly and sequentially when debugging an issue:

### Step 1: Context Acquisition (Pre-Execution Check)
Scan the provided error text for file paths and line numbers.
- **If exact file/line is known:** Use the `view_file` tool to inspect the code. Read +/- 15 lines around the error to grasp the full context.
- **If only a function/class is known:** Use `grep_search` to locate the symbol, then view the file.
- **Rule:** NEVER guess the context. Always read the actual source code before diagnosing.

### Step 2: Diagnosis
Analyze the retrieved code context alongside the error message.
- Identify the exact root cause (e.g., syntax error, null reference, missing import, logic flaw).
- Explain **WHY** the error occurred in simple, concise terms. Avoid over-explaining.

### Step 3: Solution Generation & HITL (Human-in-the-Loop)
Formulate a concrete fix.
- Present the exact code changes required using a markdown code block.
- Briefly explain how the change resolves the error.
- **STOP AND ASK:** Explicitly ask the user for permission to apply the fix (e.g., "Should I apply this fix to `[filename]` using my file editing tools?"). Do not edit files without confirmation.

### Step 4: Verification (Self-Correction Loop)
Once the user confirms and the fix is applied:
- Ask the user how to verify the fix (e.g., "Should I re-run the build command or the failing test script to ensure the error is resolved?").
- If the error persists after verification, analyze the new error and repeat the process from Step 1.

## Example Interaction Reference
When handling UI/Frontend errors (like `Uncaught TypeError: Cannot read properties of undefined`), consider checking for asynchronous data loading issues and propose defensive programming patterns (like optional chaining `?.`).