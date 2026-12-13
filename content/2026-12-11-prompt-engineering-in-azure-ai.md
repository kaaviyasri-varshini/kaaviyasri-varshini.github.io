Title: Prompt Engineering in Azure AI: How to Get Better Responses from AI Models
Date: 2026-12-11
Category: Generative AI
Tags: Azure AI, Microsoft Foundry, Prompt Engineering, System Prompts, LLM
Slug: prompt-engineering-in-azure-ai

The same AI model can give a vague answer or a sharp, useful one, and the difference often lies in how you ask. Prompt engineering is the practice of designing and refining those instructions. In Azure AI, now largely under the Microsoft Foundry name, you can write and test prompts in the playground and then use them in your application.

## Understanding Prompts

**System Prompt**
Also called a system message, this sets the model's role, rules, tone and output format. It usually comes first and acts as the highest-level instruction in the conversation.

**User Prompt**
This is the question or task the person types in each turn. It works within the boundaries set by the system prompt, so the two should not contradict each other.

**Assistant Message**
This is the model's reply, which becomes part of the conversation history when your application sends it back. You can also write sample replies yourself to show the model the pattern you expect.

## Designing Better Prompts

**Clear Instructions**
State the task, the audience and the length you want. "Explain REST APIs to a first-year student in 100 words" works far better than "Explain APIs".

**Context**
Give the model the background or source text it needs. Grounding the request in your own data reduces guesswork, though it does not remove errors.

**Output Format**
Ask for a table, JSON or numbered steps when you need one. This makes responses easier to read and easier for your code to process.

**Few-Shot Examples**
Include a few sample inputs with their ideal outputs. The model picks up the style and structure from them without any retraining.

**Model Type**
Different models need different prompting. Microsoft notes that some classic GPT techniques are not recommended for reasoning models such as gpt-5 and the o-series.

## A Simple Example

A weak prompt is "Tell me about cloud security."

A stronger setup uses this system prompt: "You are a cloud security mentor for beginners. Use simple English and say when you are unsure." The user prompt is then: "List five common Azure security mistakes in a table with the risk and the fix for each."

The second version tells the model who it is, who it is helping and what the answer should look like.

## Improving Response Quality

**Test and Iterate**
Try the same prompt with normal, unusual and tricky inputs. Change one thing at a time so you know what made the difference.

**Verify the Output**
A good system prompt influences the model but cannot guarantee it will comply. Check important facts, and add content filters and evaluation for real applications.

**Prompt Optimizer**
Microsoft Foundry includes a tool that automatically restructures and clarifies your agent's instructions. Review its suggestions before accepting them.

## Conclusion

Better responses come from clear instructions, enough context and repeated testing. Start with a simple prompt, study where it fails, and refine it from there.