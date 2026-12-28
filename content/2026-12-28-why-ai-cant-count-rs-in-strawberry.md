Title: Why Can't AI Count the R's in "Strawberry"?
Date: 2026-12-28
Category: Generative AI
Tags: LLM, Tokenization, AI Basics, Beginners
Slug: why-ai-cant-count-rs-in-strawberry
Cover: images/strawberry-ai-counting.png

![AI counting R's in strawberry](/images/strawberry-ai-counting.png)

Ask a child how many R's are in "strawberry" and they can point at each one and count three. Some AI models have famously answered two. How can a tool that writes code stumble on this? The answer starts with how it reads.

## How AI Reads Text

**Token**
A token is a small chunk of text that the model works with. It can be a whole word, part of a word, a single letter or a punctuation mark.

**Tokenization**
This is the step that cuts your sentence into tokens before the model sees it. For example, "strawberry" might be split into "str" and "awberry", though the exact split differs between models.

**Token ID**
Each token is turned into a number. The model receives these numbers, not a row of separate letters.

## Why Counting Goes Wrong

**Hidden Letters**
Imagine reading with stickers that cover whole chunks of each word. You may know the word well, but counting its letters means remembering what is under each sticker.

**Prediction, Not Counting**
A language model predicts the next token based on patterns it has learned. It does not automatically run a letter-by-letter counter unless it works through the spelling or uses a tool.

## How to Get a Better Answer

**Spell It Out**
Ask the model to write the word one letter at a time and then count. This puts the letters in front of it, which often helps, but does not guarantee a correct answer.

**Use Code**
A program can check each character exactly. In Python, this takes one line:

    print("strawberry".count("r"))

Here, "strawberry" is the text being searched, .count("r") counts the lowercase r's in it, and print() shows the result, which is 3.

## Takeaway

**Know the Tool**
A wrong letter count does not mean the model is useless. It shows that AI processes text differently from us, so exact tasks are worth checking.