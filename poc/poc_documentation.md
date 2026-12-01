# ClearPath – POC Documentation

**Tool:** n8n · **Model:** gpt-4o-mini · **Full Round 1 documentation:** [`../n8n/workflow_documentation.md`](../n8n/workflow_documentation.md)

## What the POC does

A person types a question about everyday life in Germany and picks a language in a simple n8n form. The AI sorts the question (emergency / urgent / complex / routine), answers **only from a list of official facts** with source links, and translates the answer. Emergencies are never answered by AI, only with fixed emergency numbers. For complex cases, a consultant gets an email.

**AI capability shown:** sorting questions, answering from given facts, translation.

## Small update after Round 1

Based on the Round 1 feedback, I added the **urgent** category, **Ukrainian and Romanian** (12 languages), a rule to **copy deadlines exactly**, and kept the name "ClearPath" untranslated.

| File | What it is |
|---|---|
| `poc_workflow.json` | The updated n8n workflow (email addresses replaced) |
| `poc_canvas.png` | Screenshot of the workflow |
| `test_urgent_ukrainian.png` | Urgent question, answered in Ukrainian |
| `test_deadline_jobloss.png` | Job-loss question with the correct deadline |

## Limits vs production

Facts are written by hand in the prompt, there is no voice, letter scanner or map, and the emergency text is only in English.

## How to reproduce

Import `poc_workflow.json` in n8n, add your own OpenAI and SMTP credentials, replace the placeholder emails, and open the form link.

## From POC to MVP

The MVP keeps the same flow (sort → answer from official facts → translate) but rebuilds it in **LangGraph + Streamlit**, and adds voice, a letter scanner, "Near me" and a first-arrival checklist (see [`../mvp/mvp_documentation.md`](../mvp/mvp_documentation.md)).