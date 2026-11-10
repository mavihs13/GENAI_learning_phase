# Chains Folder Guide

This folder contains small LangChain examples that demonstrate how prompts, models, parsers, and runnable chains can be composed.

All examples require a Groq API key available as `GROQ_API_KEY` in the repository `.env` file. Dependencies are listed in `requirements.txt`.

## `paraller.py`

### What

`paraller.py` creates a document-generation workflow that:

1. Accepts a topic from the user.
2. Generates short notes for the topic.
3. Generates a simple quiz from those notes.
4. Produces notes and quiz together in one merged document.
5. Prints an ASCII graph of the LangChain workflow.

The main LangChain components used are:

- `ChatGroq` - sends prompts to a Groq-hosted chat model.
- `PromptTemplate` - formats runtime values into prompts.
- `StrOutputParser` - converts model responses into plain strings.
- `RunnableParallel` - runs branches of a workflow in parallel.
- The pipe operator (`|`) - combines LangChain runnable components into a chain.

### Why

This example demonstrates parallel composition. Without `RunnableParallel`, the notes and quiz could be processed only after separate sequential calls. Here, the quiz branch is built from the notes branch while the workflow is composed, and both required document sections are represented as named parallel outputs:

```text
topic
  |
  +--> notes_chain ------------> notes
  |
  +--> notes_chain -> prompt2 -> quiz -> quize

notes + quize
  |
  +--> merge_chain
  |
  +--> final document
```

The dictionary keys `notes` and `quize` are passed to `prompt3`, whose placeholders use these keys.

### When to use it

Use this pattern when a workflow has independent or partially shared tasks that consume the same input or intermediate output:

- Generating summaries and quizzes from the same document.
- Translating text and extracting keywords at the same time.
- Producing multiple views of the same answer.
- Splitting work across two model calls while merging the results later.

It is not necessary for simple one-prompt, one-response interactions. Prefer `simpleChain.py` for that case.

### How the code works

1. `load_dotenv()` loads environment variables from `.env`.
2. `StrOutputParser()` is created once and reused wherever plain text is required.
3. `model1` and `model2` use `openai/gpt-oss-20b` through Groq.
4. `prompt1` asks the model to create small notes for `{topic}`.
5. `prompt2` asks the model to create a simple quiz for `{notes}`.
6. `prompt3` merges `{notes}` and `{quize}` into one document.
7. `notes_chain` is the prompt-to-model-to-parser chain for notes.
8. `parallel_chain` produces the `notes` and `quize` values.
9. `merge_chain` combines both values into the final answer.
10. `chain.invoke({'topic': topic})` executes the complete workflow.
11. `chain.get_graph().print_ascii()` prints the chain structure.

### Input and output

Example input:

```text
Enter your topic:
Python decorators
```

Example output shape:

```text
Notes:
- [short explanation]
- [key idea]

Quiz:
1. [question]
2. [question]
...
```

The exact wording depends on the model and API response.

### Important behavior

- If the topic contains only whitespace, the script prints `please enter the valid topic:` and does not invoke the chain.
- Two separate `ChatGroq` instances are created, even though they currently use the same model name.
- The quiz value is named `quize` in the code. It is misspelled but consistent across `RunnableParallel` and `prompt3`.
- `prompt1` and `prompt2` run through the `notes_chain` setup: the second branch reuses `prompt1`/`model1` to obtain notes and then asks `model2` for a quiz.
- The final merge is performed by `model1`, not by deterministic Python string formatting.

### Potential improvements

- Rename `paraller.py` to `parallel.py`.
- Rename `quize` to `quiz` throughout the code.
- Capitalize and refine user-facing prompts and messages.
- Set `temperature` explicitly when reproducibility or creativity needs to be controlled.
- Correct the merge prompt to describe the desired document format:

  ```text
  Combine the following notes and quiz into a structured document.
  Notes: {notes}
  Quiz: {quize}
  ```

- Add a `try/except` block for missing API keys or network/API errors.
- Add tests for blank input and chain output shape.

### Run

From the repository root:

```powershell
python .\Chains\paraller.py
```

Required environment:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

## Other files in this folder

### `simpleChain.py`

A basic sequential example. It sends a topic to a prompt, calls `ChatGroq`, parses the response as a string, prints it, and prints the chain graph. Use this when learning LangChain composition or building a single-step prompt.

### `sequential.py`

A two-step chain. It first creates detailed notes and then summarizes those notes in five lines. Use it to learn sequential data flow, where the output of one runnable becomes input to the next runnable.

### `conditional.py`

A sentiment-routing example. It:

1. Parses feedback as positive or negative using `PydanticOutputParser`.
2. Uses `RunnableBranch` to choose a response prompt.
3. Uses `RunnableLambda` as the fallback for an invalid classification.

Use this pattern when one model result decides which workflow branch should run.

## Learning order

1. Start with `simpleChain.py` for prompts, models, parsers, and the `|` operator.
2. Study `sequential.py` for passing output from one step into another.
3. Study `conditional.py` for classification and branch routing.
4. Finish with `paraller.py` for named parallel execution and merging results.
