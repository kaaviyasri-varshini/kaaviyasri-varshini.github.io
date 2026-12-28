Title: A2UI: When AI Agents Reply with Screens, Not Just Text
Date: 2026-12-27
Category: Generative AI
Tags: A2UI, AI Agents, Generative UI, Google
Slug: a2ui-agents-reply-with-screens
Cover: images/github-agentic-workflows-copilot-student.png

![AI Agent Interface](/images/github-agentic-workflows-copilot-student.png)

Imagine asking a chatbot to book a table. It asks for the date, then the time, then the number of people, one message at a time. What if it showed you a small booking form instead? That is the idea behind A2UI, Google's open protocol for agent-driven interfaces.

## What Is A2UI?

**Agent-to-UI**
A2UI lets an AI agent describe a screen, such as a card, a form or a button. Your app then draws it using its own components.

**Data, Not Code**
The agent sends a description written in JSON, not a program to run. This limits what it can put on your screen.

**Catalog**
The catalog is the list of components your app allows. It works like a menu: the agent can order only what is on it.

## How It Works

**The Request**
You ask for something, for example "Book a table for tonight."

**The Description**
The agent picks components from the catalog and describes how to arrange them and what data they show.

**The Rendering**
A renderer in your app turns that description into a real screen, so it can match your app's look.

**The Action**
You fill in the form or press a button, and your response goes back to the agent.

## Why It Matters

**Less Back and Forth**
One form can replace several questions and answers.

**One Description, Many Platforms**
The same idea can work on web and mobile, as long as each app has a matching renderer and catalog.

## Things to Keep in Mind

**Setup Needed**
The agent cannot draw screens on its own. Your app needs a renderer and a catalog.

**Still Check Actions**
A safe-looking screen can still show wrong details, so confirm bookings and payments before they go through.

## Takeaway

**Start Small**
Try one card or one form first, then add more components as you need them.