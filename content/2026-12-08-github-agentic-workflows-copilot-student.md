Title: I Tried GitHub Agentic Workflows on Copilot Student: 9 Red Runs and What I Learned
Date: 2026-12-08
Category: Developer Tools
Tags: GitHub Actions, Copilot, AI Agents, CI/CD, GitHub
Slug: github-agentic-workflows-copilot-student
Featured_Image: /images/github-agentic-workflows-copilot-student.png
Cover: /images/github-agentic-workflows-copilot-student.png


I was asked to learn about "Copilot workflows" and build a proof of concept. I started with zero knowledge. The setup worked, but the AI step never did.

![I Tried GitHub Agentic Workflows on Copilot Student](/images/github-agentic-workflows-copilot-student.png)

## What is a GitHub Agentic Workflow?

It is an AI agent running inside GitHub Actions. You describe a goal mostly in plain English, and the agent works out the steps.

```
Trigger → GitHub Actions → AI agent → Output
```

## What I Tried to Build

A **daily repo status report** for my FastAPI string reverser app, posted as a GitHub Issue.

## Setup

```bash
brew install gh
gh auth login --scopes repo,workflow
gh extension install github/gh-aw
gh aw add-wizard githubnext/agentics/daily-repo-status
```

I chose the Copilot engine and a daily schedule, added a fine-grained token with the **Copilot Requests** permission, and merged the pull request the wizard created.

## Where It Broke

My first hurdle was local: `gh` was an alias for another command. `type -a gh` revealed it.

Then the workflow runs started failing:

| What I tried | What happened |
|---|---|
| Default model routing | `no_route` |
| `gpt-5-mini` | Model not supported |
| `claude-haiku-4.5` and `claude-haiku-5.5` | `502 Upstream request failed` |

After nine runs, I still had no successful report.

## How I Debugged

```bash
gh aw audit <run-id>
gh aw version
copilot --model auto -p "Reply with exactly: OK"
```

The audit showed where each run failed. The last command was the useful test: Copilot replied `OK` on my machine, so my account could run a request locally.

## The Likely Cause

Copilot Student offers only Auto model selection. [A gh-aw issue](https://github.com/github/gh-aw/issues/85187) reports similar failures on a Student account. I suspect a compatibility limit between the two, but it is **not confirmed**.

## What I Learned

- Read the logs before changing settings.
- A model appearing in a list does not mean your plan can use it.
- Working locally does not guarantee working in CI.
- Check plan support before starting a POC.
- Pause a failing scheduled workflow with `gh aw disable`.
- A POC that finds a limitation is still a result.

## What's Next

I plan to try a Copilot plan with the required model access, or another engine for the demo.
