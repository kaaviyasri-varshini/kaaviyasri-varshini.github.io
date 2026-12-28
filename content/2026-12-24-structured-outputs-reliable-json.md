Title: Structured Outputs: Getting Reliable JSON from an LLM
Date: 2026-12-24
Category: Generative AI
Tags: LLM, JSON, Python, Validation
Slug: structured-outputs-reliable-json
Cover: images/structured-outputs-json.png

![Structured Outputs and JSON](/images/structured-outputs-json.png)

You ask a model for JSON and it replies, "Sure! Here is your data," followed by the JSON. A person can read that easily, but your program cannot parse it. Structured outputs help make replies predictable.

## Getting the Right Shape

**Schema**
A schema lists the fields you expect and their types. For a contact, that could be a name and an email, both text.

**Built-In Support**
Many model APIs can constrain a reply to a schema. Use this where available, since it is more dependable than only asking nicely.

**Validation**
Still check the reply in your code. Correctly shaped JSON can contain a wrong or made-up value.

## When Validation Fails

**Retry With the Error**
Tell the model what went wrong and ask again. Limit the number of tries so it cannot loop forever.

**Fail Safely**
If every try fails, return nothing and log the problem or ask a person to check. Do not guess the missing values.

## A Small Example

```python
import json

def get_contact(call_model, prompt, tries=3):
    for attempt in range(tries):
        reply = call_model(prompt)
        try:
            data = json.loads(reply)
            if isinstance(data, dict) and isinstance(data.get("name"), str) and isinstance(data.get("email"), str):
                return data
            error = "name and email must be text"
        except json.JSONDecodeError as e:
            error = str(e)
        prompt += f"\nYour last reply failed: {error}. Return only JSON."
    return None
```

## Line by Line

1. `import json` loads Python's JSON tools.
2. `def get_contact(...)` defines the function. `call_model` is your own function that sends a prompt and returns text.
3. `for attempt in range(tries):` allows up to three attempts by default.
4. `reply = call_model(prompt)` gets the model's answer.
5. `try:` starts a block where parsing errors can be caught.
6. `data = json.loads(reply)` turns the JSON text into Python data.
7. `if isinstance(...)` checks that the result is an object with text for both fields.
8. `return data` sends back the valid result and stops.
9. `error = "name and email must be text"` records a wrong shape.
10. `except json.JSONDecodeError as e:` handles a reply that is not valid JSON.
11. `error = str(e)` saves the parser's message.
12. `prompt += ...` adds the error to the next request.
13. `return None` reports that all attempts failed.

## Takeaway

**Trust, Then Verify**
Ask for a clear structure, validate every reply and decide in advance what happens when it fails.