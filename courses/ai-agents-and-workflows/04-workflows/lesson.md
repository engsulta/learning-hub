# Build a workflow from upload to approved draft
Summary: A reliable workflow gives each model call a narrow job and checks its result before the next step can use it.
Source: [AI Agents & Workflows – The Practical Guide](https://acad.link/ai-agents) · Maximilian Schwarzmüller · Section 4 · 26–65
Kind: course
Learned: 2026-12-31
Level: Intermediate
Tags: n8n, Python, structured outputs, prompting, control flow
Series: AI Agents & Workflows
Part: 4

## The big idea

```flow
From document to summary | The route stays fixed even when the words change.
Upload | Accept a document
Extract | Read plain text
* Summarize | Ask for the main finding
Save | Write the checked result
```

In the visual example, a form starts an n8n workflow. A later node extracts the uploaded text. The model receives that text with a summarization instruction. The Python example accepts a string or file and writes a summary. In both, you can predict the next operation before you see a single sentence.

## How it works

### Make each boundary visible

| Stage | Visual workflow | Python equivalent |
| --- | --- | --- |
| Input | Form submission | Read a file or argument |
| Prepare | Extract text | Reject empty input |
| Generate | Model node | Send a request and inspect the response |
| Deliver | Output node | Save validated text |

Run one example through each stage. If the summary includes navigation links, inspect the extracted text first. The course's web example separates cleaning the page from writing the post. A small model may be enough to remove menus and footers. Compare its results against a few pages where a menu resembles real content.

### Separate examples from live data

A **few-shot prompt** shows a model a few completed examples. To draft a post, give it examples of tone and length, then supply today's article separately. A sentence about last year's sales in a style example must never become evidence for today's story.

The programming lessons move from raw HTTP requests to a provider SDK and a local model through Ollama. With any of these, inspect failure responses before reading text. Measure cost per usable draft, including retries.

### Give the next step predictable fields

A **schema** defines the shape of an answer. For example, require a string called `headline` and a list called `claims`. The course shows a JSON schema and a typed Python model using Pydantic. A schema can enforce a list of strings while every claim in it is wrong. Compare claims with the source separately.

```tree
After the article is approved | Two independent tasks can use the same approved text.
Approved article
  Thumbnail | Generate an image brief
  Social post | Apply the style examples
```

The two branches can run in parallel. If a thumbnail needs the final social headline, put that step after the headline instead. A conditional branch can skip image generation entirely when the destination accepts only text.

## In practice

### Try the review gate without an API key

This Python example simulates three responses. A reviewer still needs to check factual accuracy. The code only decides whether a draft is ready for that review.

```python review.py
def route(draft):
    if not isinstance(draft, dict):
        return "retry"
    title = draft.get("headline")
    claims = draft.get("claims")
    if not isinstance(title, str) or not title.strip():
        return "retry"
    if not isinstance(claims, list) or not claims:
        return "check source"
    if not all(isinstance(c, str) and c.strip() for c in claims):
        return "retry"
    return "review"

print(route({}))
print(route({"headline": "June", "claims": []}))
print(route({"headline": "June", "claims": ["12 orders"]}))
```

The outputs are `retry`, `check source` and `review`. Cap retries. If the input contains no evidence, asking again can cost money without improving the draft.

### Approve the exact output

Show the article, destination and attachments together. Save the approved version before calling an external service such as Slack. If delivery times out, check for an existing post before retrying. A lost acknowledgment can hide a successful send.

## Watch out

The programming deep dive uses older examples. Check the [structured output guide](https://developers.openai.com/api/docs/guides/structured-outputs/) before adapting provider-specific code. Handle refusals and incomplete responses. Treat text inside uploaded documents as material to summarize, even if it contains instructions to publish something.

## Check yourself

```quiz
A post invents a number that appeared in a style sample. What should change? | Separate style examples from factual input and check each number against the current article.
A valid response contains an empty list of claims. Why stop? | The next step lacks evidence even though the field has the expected type.
Can the thumbnail and social post run together if both need only the approved article? | Yes. Neither consumes the other's output.
Slack times out after a send. Why check the channel first? | The message may already exist. A blind retry can duplicate it.
```

## Keep this

- Lectures 27–36 cover the [visual workflow](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/basic-visual-ai-workflow) and [Python summary](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/basic-ai-workflow).
- Lectures 38–58 cover requests, examples, local models and structured responses.
- Lectures 59–64 cover [content generation and delivery](https://github.com/mschwarzmueller/ai-agents-workflows-course/tree/main/code/02-ai-workflows). Draw dependencies before adding parallel calls.
