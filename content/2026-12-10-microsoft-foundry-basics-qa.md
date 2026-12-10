Title: Microsoft Foundry Basics: A Quick Q&A
Date: 2026-12-10
Category: Cloud AI
Tags: Microsoft Foundry, Azure AI Search, RBAC, Governance
Slug: microsoft-foundry-basics-qa


## Foundry Structure

**What is a Foundry resource?**
It is the top-level boundary where admins manage networking, security, model deployments and connections.
Think of it as an office building that sets the common rules.

**What is a project?**
It is a separate room inside that building for one use case, with its own agents, files and evaluations.
Projects can reuse the resource's model deployments and connections.

## Identity and Access

**Why use a managed identity?**
It lets your app authenticate without storing credentials in code.
It still needs the right roles on every resource it accesses.

**Which role should a developer get?**
Foundry User gives the minimum permissions to build and test in an existing project.
Where possible, assign it to a Microsoft Entra group rather than to each person.

## Connecting Azure AI Search

**Does adding a connection grant access?**
No. For Foundry agents using keyless authentication, the project managed identity needs Search Index Data Contributor and Search Service Contributor.
These roles must be assigned on the search service.

**Can projects share one search service?**
Yes, if its security, capacity and cost setup suits them all.
Separate indexes organize data, but they don't restrict access by themselves.

## Key Takeaway

**Secure each resource**
Foundry's controls don't automatically extend to connected services.
Configure access, networking and Azure Policy for each of them.