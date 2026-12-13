Title: RAG in Azure: How AI Applications Retrieve Information Before Answering
Date: 2026-12-12
Category: Generative AI
Tags: RAG, Azure AI Search, Foundry IQ, Microsoft Foundry, Hallucinations
Slug: rag-in-azure

A language model answers from what it learned during training, so it does not automatically know your company's policies or last week's updates. When it lacks a fact, it may still produce a confident but wrong answer, called a hallucination. Retrieval-Augmented Generation (RAG) reduces this by fetching relevant information first and asking the model to answer from it.

## How RAG Works

**Indexing**
Documents such as PDFs and Word files are split into smaller chunks and stored in a search index. Each chunk is often converted into an embedding, a list of numbers that captures its meaning.

**Retrieval**
When a user asks a question, the application searches the index for the most relevant chunks. This happens before the model writes anything.

**Augmentation**
The retrieved chunks are added to the prompt along with the question. An instruction such as "answer only from these sources" keeps the model focused.

**Generation**
The model writes the answer using the supplied material. The application can show citations so the user can check the source.

## RAG Building Blocks in Azure

**Azure AI Search**
This is the retrieval layer, which Microsoft now also presents as Foundry IQ. It supports vector, keyword and hybrid search, so it can match both meaning and exact words.

**Models in Microsoft Foundry**
A chat model reads the retrieved content and composes the reply. An embedding model helps turn documents and questions into vectors.

**Agentic Retrieval**
Instead of running a single search, the system uses AI to plan, search and combine answers. This helps with complex questions that need information from several places.

## A Simple Example

An employee asks, "How many days of leave can I carry forward?" The application searches the HR handbook, finds the leave policy section and sends it to the model with the question. The model answers from that section and points to it. If nothing relevant is found, it should say so instead of guessing.

## Reducing Hallucinations

**Grounding**
Answers tied to real documents are less likely to be invented. RAG lowers the risk but does not remove it, because the model can still misread a source.

**Good Retrieval**
If the wrong chunk is retrieved, the answer will likely be wrong too. Clean documents, sensible chunk sizes and hybrid search all help.

**Verification**
Test with questions whose answers you already know, including some your documents cannot answer. Check that the citations really support what the model says.

## Conclusion

RAG lets an AI application look things up before it speaks. Its quality depends on both the retrieval and the prompt, so test the two together.