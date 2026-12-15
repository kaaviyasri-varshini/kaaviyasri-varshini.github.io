Title: Foundry SDK or OpenAI SDK? Here's What I Figured Out Today
Date: 2026-12-15
Category: Generative AI
Tags: Microsoft Foundry, Azure, OpenAI SDK, Python, GenAI
Slug: foundry-sdk-vs-openai-sdk

I spent today going through the "Develop a generative AI chat app with Microsoft Foundry" module on Microsoft Learn. The unit that got my attention was about picking an endpoint and an SDK. Before I wrote any chat code, I wanted to know which door to walk through. Here's what I found.

## The Four Decisions Before You Write Code

Every Foundry project gives you a few choices up front. Getting them right early saves a lot of rewriting later.

**Endpoint**
Each project exposes two endpoints: a Project endpoint and an Azure OpenAI endpoint. They're not interchangeable. Which one you use decides which SDK makes sense.

**Client SDK**
You can use the Foundry SDK or the plain OpenAI SDK. Both give you an OpenAI-compatible client that can send prompts to a model. The difference is in what else each one can do around that.

**Authentication**
For production, Microsoft recommends Microsoft Entra ID, which means your app runs under a real identity. Key-based and token-based options exist too, but they're better suited to quick experiments.

**Chat API**
The OpenAI client supports ChatCompletions and Responses. Responses is the recommended one for new projects. ChatCompletions is older, but it works with a huge range of models and platforms, so it isn't going away.

## Route One: Foundry SDK + Project Endpoint

This route goes through the project endpoint, which looks like `https://{resource-name}.services.ai.azure.com/api/projects/<project-name>`. You'll find it on your project's Overview page in the Foundry portal.

**Installing it**
You only need `pip install azure-ai-projects`. It pulls in `openai` and `azure-identity` automatically. The chat client inside the Foundry SDK is derived from the OpenAI SDK, so the pieces fit together.

**AIProjectClient**
This is the main object. You create it with your endpoint and `DefaultAzureCredential()`. It handles the Foundry-specific work: reading connections, accessing project config, turning on tracing, and managing datasets and indexes.

**Getting a chat client**
Once you have the project client, calling `get_openai_client()` gives you an OpenAI-style client. From there, sending prompts to your deployed models looks the same as it would with the OpenAI SDK.

One practical note: `DefaultAzureCredential` only works if you're signed in. The easiest way for me was running `az login` in the terminal first. Also, each language SDK (Python, .NET, JavaScript) is maintained separately, so feature parity isn't guaranteed.

## Route Two: OpenAI SDK + Azure OpenAI Endpoint

This route uses the Azure OpenAI endpoint, shaped like `https://{resource-name}.openai.azure.com/openai/v1`. The setup is lighter: `pip install openai azure-identity`.

**Entra ID auth**
You wrap `DefaultAzureCredential` in `get_bearer_token_provider` and pass it as the `api_key`. This is the approach Microsoft prefers.

**API key auth**
It works, but treat it with care. The docs say to keep keys in Azure Key Vault and never hardcode them.

**Environment variables**
If `OPENAI_BASE_URL` and `OPENAI_API_KEY` are set, a bare `OpenAI()` picks them up automatically. That's handy for keeping code clean.

**AzureOpenAI client**
This is the exception case. You only need it when you must pin a specific Azure OpenAI API version. Otherwise the standard `OpenAI` client against the v1 endpoint is the way to go.

## So Which One Do I Pick?

The module's answer comes down to what your app needs beyond plain model calls.

**Pick the Foundry SDK when**
You need things that are specific to Foundry: Agent Service, tool invocation and approval flows, cloud evaluations, tracing and observability, project metadata and governance, or models from the catalog that aren't Azure OpenAI ones. If you're building agents or running evaluations, this is the recommended choice.

**Pick the OpenAI SDK when**
You mainly want inference with the least friction. It's ideal if you already have OpenAI-based code and want it to work with few changes, or if you want to move between OpenAI and Azure OpenAI easily. The trade-off is that you don't get agents or evaluations.

**Or use both**
This was my favorite takeaway. They're not mutually exclusive. Both work against your project, so you can use the Foundry SDK for project features and the OpenAI SDK for the actual inference in the same app.

## My Takeaway

If I'm just testing a model or porting an existing OpenAI script, I'll go straight to the OpenAI SDK. If I'm building something with agents, tracing, or evals, I'll start with `AIProjectClient` and pull the OpenAI client from it.