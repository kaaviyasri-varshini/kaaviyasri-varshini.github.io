Title: Plan and Prepare to Develop AI Solutions on Azure
Date: 2026-12-13
Category: Azure AI
Tags: Azure, Microsoft Foundry, AI-103, Generative AI, Responsible AI
Slug: plan-and-prepare-ai-solutions-on-azure

Building an AI solution on Azure starts before the first line of code. You need to know which AI capability your app needs, where to build it, which tools to use and how to keep it responsible.

## What AI Can Do

**Generative AI**
Uses large language models to create original responses to a user's request.
AI agents build on this with instructions and tools to find information and automate tasks.

**Natural Language Processing**
Helps computers understand and analyze human language.
Common uses include text classification, sentiment analysis and summarization.

**Computer Speech**
Lets applications recognize speech and reply with a spoken voice.
It powers transcription, voice interaction, translation and text-to-speech.

**Computer Vision**
Lets AI understand images, videos and live camera feeds.
It also covers generating new images and videos.

**Information Extraction**
Finds and pulls out important data from documents and forms.
It works on images, audio and other content too.

## Microsoft Foundry

**Foundry Platform**
Microsoft's platform on Azure for building and managing AI apps and agents.
It is the recommended route for most AI solutions, except very simple ones.

**Projects**
A project holds the assets for one solution: models, agents, tools and knowledge.
Each belongs to one Foundry resource, and a resource can support several projects.

**Foundry Portal**
A web interface to find, deploy and test models and to build agents.
You also manage access and find the endpoints and keys your apps need.

**Foundry SDK**
Lets you create and manage project assets through code.
It fits well into scripts and CI/CD pipelines.

## Foundry Tools

**Azure Language**
Handles entity extraction, sentiment analysis and summarization.
It also supports conversational language models and question answering.

**Azure Speech**
Provides speech-to-text and text-to-speech APIs.
It also supports real-time speech for conversational apps and agents.

**Azure Translator**
Translates text between a large number of languages.
It is useful when your application serves a multilingual audience.

**Azure Document Intelligence**
Extracts fields from complex documents such as invoices, receipts and forms.
You can use prebuilt models or train custom ones.

**Azure Content Understanding**
Analyzes multiple content types in one service.
It extracts information from documents, images, video and audio.

## Developer Tools and SDKs

**Visual Studio and VS Code**
Visual Studio is commonly preferred by .NET developers.
VS Code is a lighter editor suited to open-source languages and libraries.

**Foundry Toolkit**
A VS Code extension for managing Foundry resources and deploying models.
It includes playgrounds, agent configuration and integration code generation.

**GitHub and GitHub Copilot**
GitHub handles source control, DevOps and team collaboration.
GitHub Copilot is an AI assistant that helps you write code faster.

**APIs and SDKs**
Use the Foundry SDK for project assets and the OpenAI API for chat apps on compatible models.
Foundry Tools offer their own SDKs and REST APIs, with languages such as Python, C# and Java.

## Responsible AI

**Fairness**
AI should treat everyone fairly and avoid bias.
A loan approval system must not discriminate by gender or ethnicity.

**Reliability and Safety**
AI should perform consistently and be tested thoroughly before release.
Confidence thresholds help manage its probabilistic nature.

**Privacy and Security**
Personal data must be protected during training and in production.
Safeguards should prevent unauthorized access and misuse.

**Inclusiveness**
AI should empower and benefit all parts of society.
Involve diverse people in design, development and testing.

**Transparency**
Users should know what the system does and where its limits are.
They should also understand how their data is used and stored.

**Accountability**
People remain responsible for AI systems and their outcomes.
Solutions should follow governance, ethical and legal standards.

## Wrapping Up

Pick the capability first, then the Foundry tools and developer setup that match it.
Apply the six Responsible AI principles from the start, not after deployment.