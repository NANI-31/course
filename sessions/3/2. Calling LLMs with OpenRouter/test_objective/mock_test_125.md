# Mock Test: Calling LLMs with OpenRouter (125 Questions)

### 1. Question

A developer wants to integrate both OpenAI's GPT-4o mini and Anthropic's Claude 3.5 Sonnet into a Python application without installing separate provider SDKs or managing multiple vendor billing accounts.

Which property of OpenRouter directly solves this architectural requirement?

- [ ] **A.** OpenRouter downloads open-weight models locally so no external network calls are required.
- [ ] **B.** OpenRouter acts as a unified gateway providing a single HTTP endpoint and single API key to route requests across multiple providers.
- [ ] **C.** OpenRouter automatically translates Python functions into LangChain agent chains without HTTP requests.
- [ ] **D.** OpenRouter eliminates the need for an API key whenever free or open-weight models are selected.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** OpenRouter does not download models locally; every call is an HTTP POST request sent over the internet to OpenRouter's servers.
- **Option B (Correct):** OpenRouter acts as a single unified aggregator gateway: one endpoint (`https://openrouter.ai/api/v1/chat/completions`) and one API key allow switching providers simply by changing the `model` string (e.g., `openai/gpt-4o-mini` vs `anthropic/claude-3.5-sonnet`).
- **Option C (Incorrect):** OpenRouter does not convert raw Python into LangChain agents; it provides a standard HTTP chat-completions API.
- **Option D (Incorrect):** Even free or open-weight models on OpenRouter require a valid API key in the `Authorization` header.

</details>

---

### 2. Question

Consider the pipeline an LLM uses to predict the next token when given the prompt `"What is the capital of India?"`.

Which statements accurately describe steps in that computational pipeline? (Select every correct statement)

- [ ] **A.** A tokenizer splits the input text into tokens and converts them into numerical IDs.
- [ ] **B.** Positional embeddings are added to token embeddings so the model preserves sequence order.
- [ ] **C.** The transformer outputs a vector that is multiplied via dot product against the vocabulary and passed through Softmax to score every token.
- [ ] **D.** Setting `temperature` to `0` guarantees that the model cannot hallucinate incorrect facts.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Tokenization is the first stage, converting raw text strings into integer token IDs.
- **Option B (Correct):** Positional embeddings encode token order and are combined with dense semantic embeddings before entering the transformer.
- **Option C (Correct):** The transformer's output vector is projected against the vocabulary via dot product, and Softmax turns those scores into next-token probabilities.
- **Option D (Incorrect):** Low temperature (`0`) makes sampling deterministic, but it does not eliminate hallucinations—a model can still confidently output fabricated facts at `temperature=0`.

</details>

---

### 3. Question

In a Python project stored on GitHub, a team stores `OPENROUTER_API_KEY=sk-or-v1-abc123...` inside a local `.env` file and loads it using `python-dotenv`.

What happens if the team commits `.env` to the public repository and later deletes it in a subsequent commit?

- [ ] **A.** The key remains safe because `load_dotenv()` encrypts `.env` automatically before git stages the file.
- [ ] **B.** The key is still compromised because Git commit history retains the earlier snapshot, so the key must be rotated immediately.
- [ ] **C.** Deleting the file in a newer commit automatically invalidates the key on OpenRouter's servers.
- [ ] **D.** Only `.env.example` files can be read by Git history, so `.env` contents are never stored in commits.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `python-dotenv` only reads key-value pairs into environment variables at runtime; it never encrypts `.env` files.
- **Option B (Correct):** Git history preserves previously committed file contents even after a later deletion commit, so any exposed key must be treated as compromised and regenerated on OpenRouter.
- **Option C (Incorrect):** Git operations do not communicate with OpenRouter or revoke API keys.
- **Option D (Incorrect):** Git tracks any committed file; `.env` must be added to `.gitignore` before the first commit, while only `.env.example` with placeholders should be committed.

</details>

---

### 4. Question

```python
import os
from dotenv import load_dotenv

first_check = os.getenv("OPENROUTER_API_KEY")
load_dotenv()
second_check = os.getenv("OPENROUTER_API_KEY")
```

Assume `OPENROUTER_API_KEY` is defined only inside `.env` in the current working directory and is not already set in the OS shell.

What are the values of `first_check` and `second_check`?

- [ ] **A.** `first_check` raises a `KeyError`, and `second_check` is the key string.
- [ ] **B.** `first_check` is `None`, and `second_check` is the key string from `.env`.
- [ ] **C.** Both `first_check` and `second_check` are `None` unless `os.environ.reload()` is called.
- [ ] **D.** Both `first_check` and `second_check` equal the key string because Python parses `.env` at import time.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `os.getenv()` returns `None` rather than raising `KeyError` when a variable is missing.
- **Option B (Correct):** Before `load_dotenv()` runs, the `.env` variables are not in the process environment (`None`); after `load_dotenv()`, `.env` pairs are loaded into the environment so `os.getenv()` returns the key string.
- **Option C (Incorrect):** `load_dotenv()` immediately populates `os.environ`; there is no `os.environ.reload()`.
- **Option D (Incorrect):** Importing `load_dotenv` does not read `.env`; calling `load_dotenv()` executes the file read.

</details>

---

### 5. Question

Which practices are recommended when creating and storing an OpenRouter API key? (Select every correct statement)

- [ ] **A.** Configure an expiration window (such as one hour or one day) as a safety net when generating the key.
- [ ] **B.** Set a spending limit (key limit in USD) so the key disables automatically if usage reaches the cap.
- [ ] **C.** In Google Colab, store the key in Colab Secrets and retrieve it with `userdata.get("OPENROUTER_API_KEY")`.
- [ ] **D.** Print the full key in notebook output cells so teammates can verify which account is billed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** OpenRouter supports setting key expiration times to limit blast radius if a key leaks.
- **Option B (Correct):** Setting a custom USD key limit protects against bill shock by disabling the key once spending reaches the cap.
- **Option C (Correct):** Colab's Secrets panel (`google.colab.userdata.get`) keeps keys out of plaintext notebook cells.
- **Option D (Incorrect):** Printing a full API key exposes it in cell outputs and logs; only a short prefix (such as `OPENROUTER_API_KEY[:8] + "..."`) should ever be printed for verification.

</details>

---

### 6. Question

A student compares different ways to access LLMs programmatically, including OpenAI's official SDK, Hugging Face, LangChain, Groq, and OpenRouter.

Which descriptions accurately match these access methods? (Select every correct statement)

- [ ] **A.** Provider-specific SDKs require separate libraries, credentials, and syntax for each model vendor.
- [ ] **B.** Groq is an ultra-fast inference platform for select open-weight models, distinct from xAI's Grok model.
- [ ] **C.** LangChain is a higher-level framework for chains, RAG, and agents built on top of raw API calls.
- [ ] **D.** Hugging Face is exclusively a billing proxy for closed-source proprietary models like GPT-4o.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Official vendor SDKs (OpenAI, Anthropic, Gemini) are separate packages with vendor-specific setup and credentials.
- **Option B (Correct):** The Notes explicitly distinguish Groq (inference platform) from Grok (model from X).
- **Option C (Correct):** LangChain wraps raw LLM API calls inside abstractions for chains, RAG, and agents.
- **Option D (Incorrect):** Hugging Face is a model hub/bank primarily focused on open-weight and open-source models, not a proxy for proprietary GPT-4o billing.

</details>

---

### 7. Question

In the "postman analogy" used in the lesson notes to explain calling OpenRouter with `requests.post(url, headers=headers, json=payload)`, each Python component maps to a physical-world element.

Which mapping correctly pairs the API component with its analogy?

- [ ] **A.** `requests.post` is the letter; the payload is the postman; the URL is the door key.
- [ ] **B.** `requests.post` is the postman; the URL is the house address; the API key is the door key; the payload is the letter.
- [ ] **C.** The JSON response is the house address; `Content-Type` is the postman; the model slug is the door key.
- [ ] **D.** The API key is the letter; `temperature` is the house address; `messages` is the postman.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This scrambles the roles—`requests.post` performs the delivery (postman), not the message content.
- **Option B (Correct):** In the lesson's postman analogy, `requests.post` is the postman, the URL is the address, the API key unlocks the door, and the payload is the letter delivered to the server.
- **Option C (Incorrect):** `Content-Type` simply declares JSON formatting; it does not transport the request.
- **Option D (Incorrect):** The API key authenticates access (unlocks the door), while the payload carries the letter.

</details>

---

### 8. Question

Which HTTP method and endpoint URL are required to send a chat completion request to OpenRouter?

- [ ] **A.** `GET` to `https://openrouter.ai/api/v1/models`
- [ ] **B.** `POST` to `https://openrouter.ai/api/v1/chat/completions`
- [ ] **C.** `PUT` to `https://openrouter.ai/v1/completions/chat`
- [ ] **D.** `POST` to `https://api.openai.com/v1/openrouter/chat`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Chat completions require sending a JSON payload via `POST`, not `GET` on `/models`.
- **Option B (Correct):** All chat completion requests to OpenRouter use HTTP `POST` to `https://openrouter.ai/api/v1/chat/completions`.
- **Option C (Incorrect):** Neither the HTTP method (`PUT`) nor the path matches OpenRouter's endpoint.
- **Option D (Incorrect):** OpenRouter uses its own `openrouter.ai` domain, not `api.openai.com`.

</details>

---

### 9. Question

```python
headers = {
    "Authorization": f"Bearer{api_key}",
    "Content-Type": "application/json",
}
```

A student runs a request to OpenRouter with a valid `api_key` using the `headers` dictionary above and receives an HTTP `401` error.

Why did OpenRouter reject this request?

- [ ] **A.** `"Content-Type"` must be `"text/plain"` instead of `"application/json"`.
- [ ] **B.** The `Authorization` header is missing the required space between `Bearer` and `{api_key}`.
- [ ] **C.** OpenRouter expects the header key to be named `"X-API-Key"` rather than `"Authorization"`.
- [ ] **D.** Passing `api_key` inside an f-string automatically converts it to lowercase.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** OpenRouter JSON payloads require `"Content-Type": "application/json"`.
- **Option B (Correct):** The header value must follow the exact format `"Bearer <key>"` with a single space after `Bearer`; omitting that space causes a `401` missing/invalid authentication error even with a valid key.
- **Option C (Incorrect):** OpenRouter authenticates via the standard `Authorization: Bearer <key>` header.
- **Option D (Incorrect):** Python f-strings preserve exact character casing.

</details>

---

### 10. Question

A script written six months ago hardcoded `"model": "some-provider/some-model:free"`. Today, running that exact script returns a "model not found" error even though the API key and URL are unchanged.

What is the most durable way to prevent this issue when using OpenRouter's free tier?

- [ ] **A.** Switch the `"model"` field to `"openrouter/free"` so OpenRouter auto-routes to a currently available free model.
- [ ] **B.** Remove the `"model"` key from the payload completely so OpenRouter picks a default model.
- [ ] **C.** Append `:latest` instead of `:free` to any deprecated model slug.
- [ ] **D.** Change `"temperature"` to `0` so OpenRouter ignores retired model identifiers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Individual `:free` model slugs rotate in and out of OpenRouter's catalog as providers add or remove free access; `"openrouter/free"` is OpenRouter's auto-router over currently available free models.
- **Option B (Incorrect):** The `"model"` field is required in the chat completions payload.
- **Option C (Incorrect):** `:latest` is not a valid OpenRouter free-tier routing convention for retired slugs.
- **Option D (Incorrect):** `temperature` controls token sampling randomness and has no effect on model routing.

</details>

---

### 11. Question

Which roles are valid inside the `messages` list of an OpenRouter chat completion payload, and what are their functions? (Select every correct statement)

- [ ] **A.** `system` defines the model's persona, tone, and behavioral boundaries for the conversation.
- [ ] **B.** `user` carries the prompt, query, or instruction submitted by the human or caller.
- [ ] **C.** `assistant` supplies the model's previous replies so multi-turn continuity is preserved.
- [ ] **D.** `memory` tells OpenRouter's server to automatically store and reload earlier API calls.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The `system` role sets the assistant's overall persona and rules, typically placed first in `messages`.
- **Option B (Correct):** The `user` role holds the input query or instruction.
- **Option C (Correct):** The `assistant` role records earlier model responses within the conversation history.
- **Option D (Incorrect):** There is no `memory` role; the API is stateless, so conversation history must be explicitly resent using `user` and `assistant` messages.

</details>

---

### 12. Question

A developer sends a request containing only `[{"role": "user", "content": "What causes seasons on Earth?"}]` without including a `system` message.

How does the model handle the absence of a `system` message?

- [ ] **A.** The API rejects the request with HTTP `400 Bad Request` because `system` is mandatory.
- [ ] **B.** The model defaults to a general helpful assistant persona and answers the user prompt.
- [ ] **C.** The model echoes the user prompt verbatim without generating a completion.
- [ ] **D.** The API automatically treats the first `user` message as a `system` instruction.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Only `model` and `messages` (with at least a prompt) are required; a `system` message is optional.
- **Option B (Correct):** As noted in the lesson, the `system` role is not mandatory; when omitted, the model behaves with its default helpful assistant persona.
- **Option C (Incorrect):** The model still generates a normal completion.
- **Option D (Incorrect):** A `user` message remains a `user` turn rather than being converted to a `system` message.

</details>

---

### 13. Question

Why does the lesson compare the `messages` list to the protagonist in the movie _Ghajini_ (or handing a WhatsApp chat transcript to someone joining mid-conversation)?

What fundamental API property does this analogy illustrate?

- [ ] **A.** LLMs compress all past user requests on the server using positional embeddings.
- [ ] **B.** The chat completion API is stateless and has zero memory between HTTP requests unless the client resends the full conversation history.
- [ ] **C.** OpenRouter automatically injects the last 5 user turns into every request using the `Authorization` header.
- [ ] **D.** An LLM can only answer questions if every message has `"temperature": 0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The server does not retain or compress past requests across separate calls.
- **Option B (Correct):** Like writing notes as tattoos in _Ghajini_ or handing over a transcript, the API has no memory between calls; the client must append and resend the entire relevant `messages` history on every request.
- **Option C (Incorrect):** `Authorization` only carries authentication credentials, never conversation history.
- **Option D (Incorrect):** `temperature` is unrelated to conversational state.

</details>

---

### 14. Question

A user sends a payload with `"temperature": 1.8` instead of `"temperature": 0.0` to `"openai/gpt-4o-mini"`.

Which behaviors are expected as `temperature` increases toward `2.0`? (Select every correct statement)

- [ ] **A.** The sampling distribution over vocabulary tokens becomes less sharp, giving lower-probability tokens a greater chance of being picked.
- [ ] **B.** Outputs become more creative, varied, and potentially less strict about constraints like exact word counts.
- [ ] **C.** Outputs become strictly deterministic and identical across repeated runs.
- [ ] **D.** A neutral value like `0.7` (or `1.0`) sits between deterministic (`0`) and highly creative (`2.0`) behavior.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Higher temperature flattens the post-Softmax probability distribution, increasing the chance of picking less probable tokens.
- **Option B (Correct):** The Notes show that high temperature (e.g., `1.8`) encourages creativity and can even cause the model to exceed a strict constraint like "exactly five words".
- **Option C (Incorrect):** Deterministic behavior corresponds to `temperature=0`, not values toward `2.0`.
- **Option D (Correct):** On the `0` to `2` scale, `0` is deterministic, `~0.7`–`1.0` is neutral/balanced (ChatGPT's UI uses `~0.7`), and values toward `2` are highly creative.

</details>

---

### 15. Question

An API call returns JSON where `response_json["choices"][0]["finish_reason"]` is `"length"` rather than `"stop"`.

What does `finish_reason == "length"` tell your application?

- [ ] **A.** The model completed its thought naturally and reached an explicit stop token.
- [ ] **B.** The model refused the request due to an invalid `Authorization` header.
- [ ] **C.** Generation stopped abruptly because it hit the `max_tokens` output cap, so the response may be truncated mid-sentence.
- [ ] **D.** The prompt exceeded the `temperature` limit of `2.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Natural completion produces `finish_reason: "stop"`, not `"length"`.
- **Option B (Incorrect):** Invalid authentication returns HTTP `401` with an `"error"` JSON object, not `"choices"`.
- **Option C (Correct):** When `max_tokens` is reached before the model finishes naturally, OpenRouter cuts generation off and sets `finish_reason` to `"length"`.
- **Option D (Incorrect):** `temperature` does not cause `"length"` truncation.

</details>

---

### 16. Question

A script immediately executes `reply = response.json()["choices"][0]["message"]["content"]` after `requests.post(...)` without checking `response.status_code` or using `.get()`.

What happens when OpenRouter returns an HTTP `401` or `429` JSON body?

- [ ] **A.** `reply` evaluates to `None` automatically without raising an exception.
- [ ] **B.** Python raises a `KeyError` because error responses contain an `"error"` key instead of a `"choices"` key.
- [ ] **C.** `requests.post()` automatically retries three times before returning the JSON.
- [ ] **D.** `response.json()` returns an empty Python list `[]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Direct dictionary indexing `["choices"]` raises `KeyError` rather than returning `None`.
- **Option B (Correct):** Error responses (such as 401 or 429) have `{"error": {"message": ..., "code": ...}}` rather than `"choices"`, causing an unhandled `KeyError`.
- **Option C (Incorrect):** `requests.post()` does not retry automatically; retry loops must be written explicitly.
- **Option D (Incorrect):** OpenRouter error bodies are JSON objects (dicts) with an `"error"` field, not `[]`.

</details>

---

### 17. Question

Which practices represent defensive response parsing in Python when reading OpenRouter JSON responses? (Select every correct statement)

- [ ] **A.** Inspect `response.status_code` (or call `response.raise_for_status()` inside a `try/except`) before extracting `choices`.
- [ ] **B.** Use `.get("choices")` or `.get("choices", [])` and check that the list is non-empty before indexing element `0`.
- [ ] **C.** Use `.get("message", {}).get("content")` so missing nested keys return `None` instead of crashing with `KeyError`.
- [ ] **D.** Assume `"choices"` always has at least one item whenever `response.json()` succeeds without raising a `JSONDecodeError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Validating HTTP status first prevents treating an error JSON payload as a completion payload.
- **Option B (Correct):** Checking `if not choices:` guards against both missing `"choices"` keys and empty lists.
- **Option C (Correct):** Chained `.get()` with `{}` default prevents `KeyError` or `AttributeError` if `"message"` or `"content"` is absent.
- **Option D (Incorrect):** Valid JSON from an API error (401, 429, 400) parses cleanly via `response.json()` yet contains no `"choices"` key.

</details>

---

### 18. Question

Which statements correctly describe OpenRouter HTTP status codes and how a client should respond to them? (Select every correct statement)

- [ ] **A.** `400` indicates a bad request (such as missing `messages` or malformed payload) and should be fixed rather than blindly retried.
- [ ] **B.** `401` indicates missing or invalid authentication credentials in the `Authorization` header.
- [ ] **C.** `402` indicates insufficient account credits on a paid model call, resolved by adding credits or switching to a free model.
- [ ] **D.** `404` indicates the target URL or model endpoint was not found.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Retrying a `400` Bad Request fails identically every time; the payload itself must be corrected.
- **Option B (Correct):** `401` Unauthorized occurs when the API key is missing, invalid, or formatted improperly.
- **Option C (Correct):** The Notes highlight `402` appearing when calling a paid model without account credits.
- **Option D (Correct):** `404` Not Found is commonly caused by a typo in the endpoint URL or a retired/non-existent model path.

</details>

---

### 19. Question

What is OpenRouter's documented rate limit for free models (`:free`), and what response header can OpenRouter include on a `429` response to tell the client how long to pause?

- [ ] **A.** 5 requests per second; `X-Wait-Ms` header
- [ ] **B.** 20 requests per minute; `Retry-After` header
- [ ] **C.** 100 requests per hour; `X-RateLimit-Reset-All` header
- [ ] **D.** Unlimited requests per minute; `Content-Length` header

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pre-Read 2 explicitly states 20 requests per minute and the standard `Retry-After` header.
- **Option B (Correct):** OpenRouter's free models are capped at 20 requests per minute, and `429` responses use `Retry-After` to specify wait seconds.
- **Option C (Incorrect):** Neither 100/hour nor `X-RateLimit-Reset-All` matches the course material.
- **Option D (Incorrect):** Free models are rate-limited, and `Content-Length` measures response byte size.

</details>

---

### 20. Question

Why should a `429 Rate Limit` handler use capped exponential backoff (or `Retry-After`) instead of an immediate uncapped `while True` retry loop?

- [ ] **A.** Tight immediate retries hammer the server continuously, worsening rate limiting, while uncapped loops can hang indefinitely on persistent failures.
- [ ] **B.** Python's `requests` library forbids calling `requests.post()` more than once inside a `while` loop.
- [ ] **C.** Sleeping between retries automatically upgrades a free-tier account to paid credits.
- [ ] **D.** Exponential backoff converts a `429` error into a `404` error so `extract_reply()` can parse it.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Immediate tight retries keep colliding with the rate limit window, and omitting a maximum retry cap risks an infinite hang if the block persists.
- **Option B (Incorrect):** Python places no restriction on calling `requests.post()` inside loops.
- **Option C (Incorrect):** Waiting does not modify account billing or credits.
- **Option D (Incorrect):** Backoff simply spaces out retries until the rate-limit window resets and a `200` can succeed.

</details>

---

### 21. Question

A teammate asks why they shouldn't train and host their own custom LLM instead of calling OpenRouter via Python.

According to the lesson notes, which cost and infrastructure comparison accurately explains this trade-off?

- [ ] **A.** Training a custom LLM requires massive data and expensive GPUs (roughly USD 1M/month, or USD 4,000–5,000/month even for a heavy Colab GPU setup), whereas API calls pay only per request/token.
- [ ] **B.** Classical ML models like `y = 2x` or decision trees cost USD 1M/month, whereas LLMs train for free on CPU.
- [ ] **C.** Hosting a custom LLM is impossible in Python because transformers only run in JavaScript.
- [ ] **D.** Calling OpenRouter requires buying physical GPUs in USD before sending the first HTTP request.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes contrast classical ML models (cheap to build yourself) with LLMs (requiring huge datasets, infrastructure, ~USD 1M/month for full training, or USD 4,000–5,000/month for dedicated Colab GPUs), making API calls far more practical.
- **Option B (Incorrect):** This reverses the actual cost comparison.
- **Option C (Incorrect):** Python is the primary ecosystem for ML and LLMs.
- **Option D (Incorrect):** OpenRouter abstracts away GPU ownership; you only pay per-token usage (or use free-tier models).

</details>

---

### 22. Question

A developer writes a helper function `extract_reply(response_json)` and places a triple-quoted string `"""Safely extract the assistant's reply text from an OpenRouter response."""` on the line immediately below `def extract_reply(response_json):`.

What is that triple-quoted string called, and why is it included?

- [ ] **A.** A JSON schema payload; it is sent to OpenRouter in the HTTP header.
- [ ] **B.** A docstring; it documents the function's purpose following standard Python coding conventions.
- [ ] **C.** A system prompt; it instructs the LLM to format its response in JSON.
- [ ] **D.** An environment variable; `load_dotenv()` reads it at runtime.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A docstring lives purely in Python source code and is never transmitted in HTTP headers.
- **Option B (Correct):** A triple-quoted literal directly beneath a `def` line is a Python docstring documenting what the function does, signaling clean engineering practice.
- **Option C (Incorrect):** System prompts are dictionary items inside `payload["messages"]`.
- **Option D (Incorrect):** Environment variables live in the OS environment or `.env` file, not inside function definitions.

</details>

---

### 23. Question

In Python's `requests.post(url, headers=headers, json=payload, timeout=10)`, what is the difference between passing `json=payload` versus creating the `payload` dictionary on the preceding line?

Which statement is accurate?

- [ ] **A.** Defining `payload = {...}` sends an asynchronous pre-flight check to OpenRouter before `requests.post` executes.
- [ ] **B.** Defining `payload = {...}` only creates a local Python dictionary in memory; no network call occurs until `requests.post(...)` executes, which serializes it as JSON.
- [ ] **C.** Passing `json=payload` requires converting the Python dictionary with `json.loads()` first.
- [ ] **D.** Setting `timeout=10` caps `max_tokens` at 10 output tokens on the server.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Variable assignment in Python performs no HTTP activity.
- **Option B (Correct):** As explained in the Notes, creating the `payload` dict does not contact the model; `requests.post(..., json=payload)` serializes the dict into a JSON HTTP body and sends it.
- **Option C (Incorrect):** `json.loads()` parses a JSON string into a dict; `requests.post(json=payload)` accepts a Python dict directly and serializes it automatically.
- **Option D (Incorrect):** `timeout=10` limits how many seconds `requests` waits for a network response, not how many tokens the model generates.

</details>

---

### 24. Question

Compare how the two Pre-Reads handle `429 Rate Limit` retries vs `403 Forbidden` or `401 Unauthorized` errors.

Which statements match the recommended error-handling strategy? (Select every correct statement)

- [ ] **A.** On `401` or `403`, fail fast without retrying because the key, credits, or permissions are invalid.
- [ ] **B.** On `429`, wait using exponential backoff or the `Retry-After` header before retrying up to a bounded retry limit.
- [ ] **C.** On `requests.exceptions.Timeout`, waiting and retrying once or twice is reasonable, whereas repeated timeouts indicate a larger connectivity or server issue.
- [ ] **D.** On `requests.exceptions.ConnectionError`, immediately retrying in a tight loop without delay is the best way to restore internet connectivity.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `401`/`403` indicate authentication, credit, or permission issues that will not resolve by retrying the exact same request.
- **Option B (Correct):** `429` is transient rate limiting, which should be retried with backoff or `Retry-After` up to `max_retries`.
- **Option C (Correct):** Both Pre-Read 1 and Notes indicate a `Timeout` can be safely retried briefly, while repeated timeouts point to deeper network/server trouble.
- **Option D (Incorrect):** Pre-Read 1 warns against tight-loop retries on `ConnectionError`; surfacing a clear error is preferred over hammering locally when OpenRouter is unreachable.

</details>

---

### 25. Question

Suppose a response from OpenRouter contains `"usage": {"prompt_tokens": 24, "completion_tokens": 8, "total_tokens": 32}` and `"choices": [{"message": {"role": "assistant", "content": "The capital of France is Paris."}, "finish_reason": "stop"}]`.

Which facts can be directly concluded from this response payload? (Select every correct statement)

- [ ] **A.** The model completed its answer naturally without hitting a `max_tokens` limit.
- [ ] **B.** The input `messages` payload consumed 24 tokens and the generated reply consumed 8 tokens.
- [ ] **C.** Extracting the text via `response_json["choices"][0]["message"]["content"]` returns `"The capital of France is Paris."`.
- [ ] **D.** The API key used in the request was expired, triggering a fallback response.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `"finish_reason": "stop"` confirms natural completion rather than `"length"` truncation.
- **Option B (Correct):** `prompt_tokens` measures input tokens (`24`), `completion_tokens` measures generated output tokens (`8`), and their sum equals `total_tokens` (`32`).
- **Option C (Correct):** Traversing `choices[0]["message"]["content"]` yields `"The capital of France is Paris."`.
- **Option D (Incorrect):** An expired key produces an HTTP `401` error payload without `"choices"` or `"usage"`.

</details>

---
### 26. Question

A developer inspects the `provider` and `model` fields inside an OpenRouter JSON response after sending `"model": "openai/gpt-4o-mini"`.

What do `"model": "openai/gpt-4o-mini"` and `"provider": "Azure"` in the response signify?

- [ ] **A.** OpenRouter routed the request to an Azure-hosted deployment serving OpenAI's GPT-4o mini model.
- [ ] **B.** The request failed on OpenAI and fell back to an unrelated Meta Llama model.
- [ ] **C.** The developer accidentally sent the request to Microsoft's billing portal instead of OpenRouter.
- [ ] **D.** `provider` specifies the Python HTTP library used by the client machine.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** OpenRouter acts as a unified gateway that routes a `provider/model` slug (like `openai/gpt-4o-mini`) to an underlying inference host (such as `Azure` or `OpenAI` as observed in notebook cells 4 and 16).
- **Option B (Incorrect):** The `model` remains `"openai/gpt-4o-mini"`; it did not switch to Llama.
- **Option C (Incorrect):** The client only talks to `https://openrouter.ai/api/v1/chat/completions`.
- **Option D (Incorrect):** `provider` identifies the upstream inference provider serving the model.

</details>

---

### 27. Question

When building a multi-turn conversation in Python, a developer writes:

```python
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
]
```

After receiving `"The capital of France is Paris."`, the developer wants to ask `"What's its population?"` in a second API call.

What must happen before sending the second request so the model knows what `"its"` refers to?

- [ ] **A.** Replace the first `user` message with `"What's its population?"` and keep only 2 dictionaries in `messages`.
- [ ] **B.** Append `{"role": "assistant", "content": "The capital of France is Paris."}` and then append `{"role": "user", "content": "What's its population?"}` to `messages`.
- [ ] **C.** Send only `[{"role": "user", "content": "What's its population?"}]` with `"conversation_id": 2` in headers.
- [ ] **D.** Move the previous `user` message into the `system` role and omit the `assistant` message.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Replacing the prior user turn erases the earlier context and omits the assistant's answer (`Paris`).
- **Option B (Correct):** Continuing a multi-turn conversation requires appending both the `assistant` reply and the new `user` question to `messages`, making 4 messages sent on call 2.
- **Option C (Incorrect):** OpenRouter's chat completions endpoint is stateless and does not recall prior calls via a `conversation_id` header.
- **Option D (Incorrect):** Without the `assistant` reply, the model cannot verify what it previously answered.

</details>

---

### 28. Question

Why does the lesson emphasize that `"ChatGPT is itself an agent"` when explaining why developers must learn to call LLMs from Python?

Which reasoning captures this distinction?

- [ ] **A.** ChatGPT wraps an underlying LLM with software code (such as conversation memory and tool/interface orchestration), whereas a raw LLM alone cannot run your custom automation or external APIs.
- [ ] **B.** ChatGPT runs locally in the user's browser without HTTP requests, whereas Python requires OpenRouter.
- [ ] **C.** ChatGPT uses `requests.get` while Python scripts must use `requests.post`.
- [ ] **D.** ChatGPT does not use tokens or embeddings; only Python API calls tokenize text.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in the Notes, ChatGPT is an application/agent built in code around an LLM (managing memory, UI, and tools); building your own flight-booking agent or product feature requires calling the LLM from Python code.
- **Option B (Incorrect):** ChatGPT also communicates with backend LLM servers over the network.
- **Option C (Incorrect):** That is not the reason; the distinction is interactive web UI vs programmatic integration/automation.
- **Option D (Incorrect):** All transformer LLMs tokenize text regardless of whether accessed via web UI or API.

</details>

---

### 29. Question

A Google Colab notebook contains the code `OPENROUTER_API_KEY = userdata.get("OPENROUTER_API_KEY")` and is about to be shared publicly with a class.

Which security considerations apply to Colab Secrets and shared notebooks? (Select every correct statement)

- [ ] **A.** The secret name passed to `userdata.get(...)` must match the exact key name saved in the Colab Secrets panel.
- [ ] **B.** Printing `OPENROUTER_API_KEY[:16] + "..."` avoids revealing the full secret in cell outputs.
- [ ] **C.** You should never reuse someone else's key or leave an active key in a shared notebook; delete or revoke keys used in shared notebooks afterward.
- [ ] **D.** `userdata.get()` automatically strips `.env` files from any linked GitHub repository.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `userdata.get` looks up the exact secret identifier registered in Colab's Secrets panel.
- **Option B (Correct):** Masking output to a short prefix avoids leaking the full credential in saved notebook outputs.
- **Option C (Correct):** The Notes explicitly advise creating your own key, never reusing someone else's, and deleting keys used in shared notebooks afterward.
- **Option D (Incorrect):** `userdata.get()` simply reads Colab's Secrets store; it does not modify GitHub repositories.

</details>

---

### 30. Question

In Pre-Read 2, why did the author run the code examples against `http://localhost:8765/api/v1/chat/completions` while noting that class code uses `https://openrouter.ai/api/v1/chat/completions`?

What does this demonstrate about OpenRouter's API contract?

- [ ] **A.** Only local servers accept JSON payloads; `openrouter.ai` requires XML.
- [ ] **B.** The endpoint path, headers, request payload, and response/error JSON shapes follow a consistent HTTP contract where swapping the base URL points the exact same client code at production OpenRouter.
- [ ] **C.** `localhost:8765` automatically authenticates without needing an `Authorization` header.
- [ ] **D.** Production OpenRouter uses `temperature` values from `0` to `100`, while `localhost` uses `0` to `2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** OpenRouter natively uses JSON over HTTPS.
- **Option B (Correct):** Pre-Read 2 explicitly explains that its local mirror implements the exact same endpoint path, headers, and success/error JSON shapes so the same client code works unchanged against `https://openrouter.ai/api/v1/chat/completions`.
- **Option C (Incorrect):** Pre-Read 2's local mirror even checks the `Authorization` header and returns `401` on missing/bad keys.
- **Option D (Incorrect):** Temperature is on the `0` to `2` scale.

</details>

---

### 31. Question

A developer inspects the `usage` object in an OpenRouter response and sees `"prompt_tokens": 13`, `"completion_tokens": 8`, `"total_tokens": 21`.

Why is this `usage` dictionary critical for production applications?

- [ ] **A.** It tells the client whether the `system` prompt was ignored.
- [ ] **B.** It provides the exact input and output token counts that determine API billing cost and context-window consumption.
- [ ] **C.** It specifies how many seconds `time.sleep()` should wait before the next request.
- [ ] **D.** It lists the vocabulary size of the transformer model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `usage` reports token counts (and cost details), not whether a system prompt was followed.
- **Option B (Correct):** Pre-Read 1 notes that `usage` is the token-counting basis for per-token cost calculation and tracking context usage.
- **Option C (Incorrect):** Retry delays come from `Retry-After` headers or backoff formulas, not `usage`.
- **Option D (Incorrect):** Vocabulary size is a fixed model architecture property, not per-request `usage`.

</details>

---

### 32. Question

A student checks `json.dumps(response.json(), indent=2)` on a completion from `"openai/gpt-4o-mini"` and sees `"object": "chat.completion"`.

Which top-level keys are typically present in a successful OpenRouter chat completion response? (Select every correct statement)

- [ ] **A.** `"id"` and `"model"`
- [ ] **B.** `"choices"` (a list containing at least one dictionary with `"message"` and `"finish_reason"`)
- [ ] **C.** `"usage"` (containing `prompt_tokens`, `completion_tokens`, and `total_tokens`)
- [ ] **D.** `"error"` (always containing `"code": 200`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Successful payloads include `"id"`, `"object"`, `"created"`, `"model"`, and often `"provider"`.
- **Option B (Correct):** `"choices"` is a list of completion objects holding `"message"` (`role`, `content`) and `"finish_reason"`.
- **Option C (Correct):** `"usage"` reports input, output, and total token counts (and optional cost details).
- **Option D (Incorrect):** `"error"` only appears on failed responses (such as `401` or `429`), not on `200` success payloads.

</details>

---

### 33. Question

In `video_summary.md`, what happens right after the transformer layers produce continuous output vectors for the next token?

Which sequence of operations yields the chosen next token?

- [ ] **A.** The output vector is encrypted with `.env`, then sent back to the tokenizer.
- [ ] **B.** A dot product projection against the vocabulary followed by Softmax converts scores into probabilities over all vocabulary tokens, and sampling (shaped by `temperature`) selects the token.
- [ ] **C.** The model concatenates all `assistant` messages and chooses the longest word alphabetically.
- [ ] **D.** `requests.post` performs the Softmax calculation locally on the client CPU.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.env` stores API keys on the client; it is unrelated to transformer inference.
- **Option B (Correct):** Both Notes and `video_summary.md` describe projecting the transformer output vector against the vocabulary via dot product, applying Softmax to obtain probabilities, and picking a token according to `temperature`.
- **Option C (Incorrect):** Token selection is probabilistic over vocabulary logits, not alphabetical.
- **Option D (Incorrect):** All inference (embeddings, transformer, Softmax, sampling) executes on the remote provider's servers.

</details>

---

### 34. Question

When switching an existing OpenRouter script from `"openai/gpt-4o-mini"` to `"anthropic/claude-3.5-sonnet"`, which parts of the Python script actually need to change?

Select the minimal change required.

- [ ] **A.** Replace `requests` with the `anthropic` Python SDK and change the URL to `api.anthropic.com`.
- [ ] **B.** Change only the `"model"` string in `payload` to `"anthropic/claude-3.5-sonnet"` (assuming sufficient credits/permissions).
- [ ] **C.** Generate a brand-new OpenRouter API key specifically restricted to Anthropic.
- [ ] **D.** Change `messages` keys from `"role"`/`"content"` to `"speaker"`/`"text"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** OpenRouter's whole benefit is avoiding provider-specific SDKs and URLs.
- **Option B (Correct):** With OpenRouter, the same URL, headers, API key, and `messages` schema work across providers; only the `provider/model` string changes.
- **Option C (Incorrect):** One OpenRouter key routes across all providers hosted on OpenRouter.
- **Option D (Incorrect):** OpenRouter standardizes the `role`/`content` schema across models.

</details>

---

### 35. Question

What is a key limitation of finite context windows in long multi-turn conversations built on OpenRouter's stateless API?

How must a production application address growing `messages` histories over many turns?

- [ ] **A.** Eventually truncate or summarize older turns in `messages` so the total tokens stay within the model's context window limit.
- [ ] **B.** Stop appending `assistant` messages after turn 2 so only `user` messages remain.
- [ ] **C.** Set `max_tokens` to `-1` so the context window expands infinitely.
- [ ] **D.** Switch the HTTP method from `POST` to `GET` once the conversation exceeds 10 turns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `video_summary.md` Section 13 explicitly states that because context windows are finite, long conversation histories must eventually be truncated or summarized to stay within token limits.
- **Option B (Incorrect):** Dropping `assistant` replies breaks conversational continuity while still failing to bound long `user` histories cleanly.
- **Option C (Incorrect):** `max_tokens` caps output tokens and does not expand the model's architectural context window.
- **Option D (Incorrect):** Chat completions require `POST`.

</details>

---

### 36. Question

An engineering team builds a customer-facing writing assistant. In testing, `temperature=0.0` still occasionally produces a plausible-sounding but factually false historical date.

Why did setting `temperature=0.0` fail to prevent this error, and what does `temperature=0.0` actually guarantee?

- [ ] **A.** `temperature=0.0` disables the `system` prompt; it guarantees shorter replies only.
- [ ] **B.** `temperature=0.0` makes token selection greedy/deterministic (picking the highest-probability next token), but if the model's learned probabilities favor an inaccurate fact, it will still hallucinate confidently.
- [ ] **C.** `temperature=0.0` only works with `:free` models; paid models ignore `temperature`.
- [ ] **D.** `temperature=0.0` causes `finish_reason` to become `"length"` on every call.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `temperature` does not disable system prompts or enforce brevity.
- **Option B (Correct):** The Notes explicitly warn against assuming `temperature=0` stops hallucinations: `0` yields deterministic selection of top-probability tokens, yet the model can still generate confident falsehoods.
- **Option C (Incorrect):** Both free and paid models honor `temperature`.
- **Option D (Incorrect):** `finish_reason` becomes `"length"` only when generation hits `max_tokens`.

</details>

---

### 37. Question

A backend service processes batch summaries of customer reviews using `"max_tokens": 50`. One review summary returns `"finish_reason": "length"` and ends mid-word.

Which actions make sense in a production pipeline when `"finish_reason" == "length"` is detected? (Select every correct statement)

- [ ] **A.** Treat the output as potentially truncated rather than assuming it is a complete answer.
- [ ] **B.** Increase `max_tokens` in the payload for retries or future requests if complete summaries are required.
- [ ] **C.** Implement continuation logic (asking the model to continue with the partial reply appended) if preserving the partial generation is desired.
- [ ] **D.** Retry immediately with the exact same `max_tokens=50` payload expecting `"finish_reason": "stop"` due to rate limiting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `video_summary.md` Section 11 notes `"length"` means generation was abruptly cut off and is incomplete.
- **Option B (Correct):** Raising `max_tokens` allows the model more output budget to reach natural completion (`"stop"`).
- **Option C (Correct):** `video_summary.md` explicitly recommends considering increasing `max_tokens` or implementing continuation logic.
- **Option D (Incorrect):** `"length"` is caused by the output token ceiling, not rate limiting; repeating identical parameters will truncate again around 50 tokens.

</details>

---

### 38. Question

A student launches a local script that runs 25 rapid requests in 30 seconds against `"meta-llama/llama-3.1-8b-instruct:free"` on OpenRouter.

What should the student expect to happen after the 20th request within that minute, and how should their code react?

- [ ] **A.** Requests 21–25 will likely return HTTP `429` (rate limited); the code should inspect `Retry-After` or apply capped exponential backoff instead of hammering the endpoint.
- [ ] **B.** OpenRouter will silently switch the account to paid billing and charge USD 5 per request.
- [ ] **C.** OpenRouter will return HTTP `200` with `"finish_reason": "length"` and empty content.
- [ ] **D.** Python's `requests` library will throw a `SyntaxError` after 20 calls.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Free models on OpenRouter are capped at 20 requests per minute; exceeding 20 triggers `429`, which should be handled via `Retry-After` or capped exponential backoff.
- **Option B (Incorrect):** Free slugs do not silently convert into USD 5 charges; exceeding the limit returns `429`.
- **Option C (Incorrect):** Rate limiting returns HTTP `429` with an `"error"` JSON object, not HTTP `200`.
- **Option D (Incorrect):** `SyntaxError` is a Python parse error before execution, never an HTTP runtime limit.

</details>

---

### 39. Question

An application logs the exact failure from an OpenRouter request:
`Status 403: {"error": {"message": "Insufficient credits or model access denied", "code": 403}}`

Which diagnosis and remediation match `video_summary.md` and the course Quick Reference?

- [ ] **A.** It is a transient network blip; retry 10 times with `2 ** attempt` backoff.
- [ ] **B.** It is an authorization/credits/permissions issue (`403 Forbidden`); do not retry blindly—check account credits, spending limits, or model permissions.
- [ ] **C.** It means `"temperature"` was set above `1.0`.
- [ ] **D.** It means `.env` was missing `Content-Type: application/json`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `403` is not transient; retrying identical headers and payloads will fail again.
- **Option B (Correct):** `video_summary.md` maps `403 Forbidden` to insufficient credits or permissions for the requested model, and Pre-Read 1 notes `400/401/403` should not be retried without fixing the underlying issue.
- **Option C (Incorrect):** Invalid parameter ranges result in `400 Bad Request`, not `403`.
- **Option D (Incorrect):** `Content-Type` is an HTTP header in code, not stored in `.env`.

</details>

---

### 40. Question

A developer puts a spending cap of `USD 5` and a `24-hour` expiration on a new OpenRouter key used in a workshop demo. After 2 hours, automated tests accidentally enter a loop and spend `USD 5`.

What happens on the next API call with that key?

- [ ] **A.** OpenRouter automatically raises the spending cap to `USD 50` so tests keep passing.
- [ ] **B.** OpenRouter automatically disables the key once spending hits `USD 5`, preventing further charges (bill shock).
- [ ] **C.** The key continues working for paid models until the 24-hour expiration finishes.
- [ ] **D.** OpenRouter deletes the user's `.env` file on their laptop.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Key limits are hard caps specifically meant to prevent unexpected overruns.
- **Option B (Correct):** As stated in the Notes, once usage hits the configured key limit (e.g., USD 5), the key is automatically disabled to prevent bill shock.
- **Option C (Incorrect):** Either reaching the spending limit OR reaching the expiration disables the key.
- **Option D (Incorrect):** OpenRouter cannot access files on a local machine.

</details>

---

### 41. Question

Two engineers invoke the exact same user prompt `"Analyze this stock"` against `"openai/gpt-4o-mini"` at `"temperature": 0.3`. Engineer A sends no `system` message, while Engineer B prepends `{"role": "system", "content": "You are an expert financial markets analyst explaining concepts to beginners in simple terms."}`.

How does Engineer B's `system` message influence the response compared to Engineer A's?

- [ ] **A.** It has no effect because the model ignores `system` messages whenever `temperature < 0.5`.
- [ ] **B.** It acts like assigning a character to a film actor—shifting vocabulary, framing, and depth to match an approachable financial analyst persona.
- [ ] **C.** It prevents `requests.post` from returning `usage` metadata.
- [ ] **D.** It forces the response into `finish_reason: "length"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** System messages apply across all valid temperature values.
- **Option B (Correct):** Both the Notes (actor analogy: _Ghajini_ vs _Anniyan_) and `video_summary.md` explain that the `system` message fundamentally shapes vocabulary, depth, and tone.
- **Option C (Incorrect):** `usage` is always returned on successful chat completions.
- **Option D (Incorrect):** Only `max_tokens` causes `finish_reason: "length"`.

</details>

---

### 42. Question

A teammate reports: `"My OpenRouter script worked yesterday with deepseek/deepseek-r1:free, didn't change a single line, and today fails with a model not found error!"`

Following the Pre-Read 2 troubleshooting guide, what should you check or recommend first?

- [ ] **A.** Check `openrouter.ai/models` to see if that `:free` model rotated out of the free catalog, and consider switching `"model"` to `"openrouter/free"`.
- [ ] **B.** Delete `python-dotenv` and hardcode the API key directly into the script.
- [ ] **C.** Change `requests.post` to `requests.get`.
- [ ] **D.** Increase `temperature` to `2.0` so the model becomes available again.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read 2's Quick Reference highlights that individual `:free` slugs rotate out as providers alter free offerings; checking `openrouter.ai/models` or using `"openrouter/free"` resolves this cleanly.
- **Option B (Incorrect):** Hardcoding secrets creates a security risk and does not fix a retired model slug.
- **Option C (Incorrect):** Chat completions require `POST`.
- **Option D (Incorrect):** `temperature` does not affect model availability.

</details>

---

### 43. Question

In a production helper function `call_openrouter(payload, api_key, max_retries=3)`, a call fails with `requests.exceptions.HTTPError` whose status code is `400` (`"Input required"` because `messages` was accidentally omitted from `payload`).

What should the helper do in this case?

- [ ] **A.** Retry 3 times with exponential backoff (`1s`, `2s`, `4s`) because `400` is an `HTTPError`.
- [ ] **B.** Return the `400` error immediately without retrying, because the payload itself is malformed and retrying will fail identically.
- [ ] **C.** Strip the `Authorization` header and retry anonymously.
- [ ] **D.** Parse `e.response.json()["choices"][0]` to recover the output.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pre-Read 1 explicitly warns against retrying `400 Bad Request` errors with backoff—they fail identically every time.
- **Option B (Correct):** Only transient errors like `429` (or occasional `Timeout`) should trigger retries; `400` indicates a client payload bug that must be surfaced and fixed.
- **Option C (Incorrect):** Removing auth only turns a `400` into a `401`.
- **Option D (Incorrect):** A `400` response has an `"error"` payload, not `"choices"`.

</details>

---

### 44. Question

A chatbot service receives a `429` response from OpenRouter that includes the HTTP header `Retry-After: 5`.

Which retry behaviors follow the guidance in Pre-Read 2? (Select every correct statement)

- [ ] **A.** Read `float(response.headers.get("Retry-After", 1))` and call `time.sleep(retry_after)` before retrying.
- [ ] **B.** Cap the number of retries with a `max_retries` bound so the script cannot hang forever.
- [ ] **C.** Ignore `Retry-After` and send 50 immediate requests per second until one returns `200`.
- [ ] **D.** Provide a fallback default (such as `1` second) in `.get("Retry-After", 1)` in case a `429` response omits the header.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Respecting the server's `Retry-After` header avoids colliding with the active rate-limit window.
- **Option B (Correct):** Capping retries prevents infinite hanging if rate limits or errors persist.
- **Option C (Incorrect):** Tight-loop retries worsen rate limiting and waste network calls.
- **Option D (Correct):** `.get("Retry-After", 1)` safely supplies a default wait time if the header is absent.

</details>

---

### 45. Question

Suppose a script receives `requests.exceptions.Timeout` when calling `requests.post(url, headers=headers, json=payload, timeout=10)`.

What does `timeout=10` enforce, and why is specifying a `timeout` important in production code?

- [ ] **A.** It limits how long `requests.post` waits for the server to respond (10 seconds), preventing the program from hanging indefinitely on a stalled connection.
- [ ] **B.** It sets a 10-second `Retry-After` header on the OpenRouter server.
- [ ] **C.** It causes OpenRouter to cut off generation at 10 tokens.
- [ ] **D.** It automatically caches the previous response for 10 seconds.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing `timeout=10` ensures `requests.post` raises `requests.exceptions.Timeout` after 10 seconds instead of blocking forever if the network or upstream server stalls.
- **Option B (Incorrect):** `Retry-After` is sent by the server on `429` responses, not configured by `requests` `timeout`.
- **Option C (Incorrect):** Output length is governed by `max_tokens`, not HTTP `timeout`.
- **Option D (Incorrect):** `requests.post` performs no response caching.

</details>

---

### 46. Question

In Pre-Read 1, why did the author use `unittest.mock.patch` to test `call_openrouter()` against `429` rate limits and `ConnectionError`?

What capability does mocking provide when testing LLM API wrappers?

- [ ] **A.** It bypasses `openrouter.ai` billing so paid models become free in production.
- [ ] **B.** It simulates deterministic HTTP responses and network exceptions locally so every error-handling and retry branch is verified without hitting live rate limits or requiring external network access.
- [ ] **C.** It increases `max_tokens` beyond the model's context window.
- [ ] **D.** It encrypts `.env` files during `pytest` runs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Mocking is strictly for automated testing; it does not alter live production billing.
- **Option B (Correct):** Pre-Read 1 demonstrates using mocked HTTP calls to verify that `call_openrouter()` genuinely executes `time.sleep`, retries on `429`, and returns clean error tuples on `ConnectionError`.
- **Option C (Incorrect):** Mocking has nothing to do with model context windows.
- **Option D (Incorrect):** `unittest.mock.patch` replaces Python objects (like `requests.post`) during tests; it does not encrypt `.env`.

</details>

---

### 47. Question

A developer runs `call_llm` from Pre-Read 2 with an invalid URL `"https://openrouter.ai/api/v1/chat/completion"` (missing the trailing `s`).

Which HTTP status code and remediation apply?

- [ ] **A.** Status `404` (Not Found) — inspect and fix the endpoint URL to `/api/v1/chat/completions`.
- [ ] **B.** Status `402` (Payment Required) — purchase additional USD credits.
- [ ] **C.** Status `200` (Success) — OpenRouter auto-corrects misspelled URL paths.
- [ ] **D.** Status `401` (Unauthorized) — regenerate `.env` using `load_dotenv()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes state that `404 Not Found` is the most common HTTP error and usually means an incorrect URL (such as missing the trailing `s` in `completions`).
- **Option B (Incorrect):** `402` indicates missing credits, not a wrong URL path.
- **Option C (Incorrect):** HTTP APIs do not auto-correct invalid route paths to `200`.
- **Option D (Incorrect):** Authentication headers are not the cause of a `404` path typo.

</details>

---

### 48. Question

Look at the multi-turn `chat(user_query)` function from `video_summary.md`:

```python
conversation_history = [
    {"role": "system", "content": "You are a helpful programming tutor."}
]

def chat(user_query):
    conversation_history.append({"role": "user", "content": user_query})
    payload = {"model": "openai/gpt-4o-mini", "messages": conversation_history}
    res = requests.post(URL, headers=headers, json=payload).json()
    reply = res["choices"][0]["message"]["content"]
    conversation_history.append({"role": "assistant", "content": reply})
    return reply
```

What happens to `conversation_history` if `requests.post(...)` returns a `429` error response?

- [ ] **A.** `res["choices"]` raises a `KeyError` before `conversation_history.append({"role": "assistant", ...})` runs, leaving an unanswered `user` message dangling in `conversation_history`.
- [ ] **B.** `chat()` automatically retries with `2 ** attempt` backoff and pops the failed `user` message.
- [ ] **C.** `res["choices"][0]["message"]["content"]` returns `"Rate limited"` and saves it as an assistant turn.
- [ ] **D.** `conversation_history` resets to an empty list `[]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `chat()` neither checks `status_code` nor handles exceptions before indexing `res["choices"]`, a `429` response (which has `"error"` instead of `"choices"`) raises `KeyError`, while the `user` message was already appended at the top of the function.
- **Option B (Incorrect):** No retry loop or rollback exists in this minimal snippet.
- **Option C (Incorrect):** `429` error JSON has no `"choices"` key.
- **Option D (Incorrect):** Nothing clears `conversation_history`.

</details>

---

### 49. Question

A team creates a `.env.example` file alongside `.env` in their repository.

What should `.env.example` contain, and why is it committed to Git while `.env` is ignored?

- [ ] **A.** `.env.example` contains placeholder variable names (e.g., `OPENROUTER_API_KEY=your-key-here`) to document required configuration for teammates without exposing real secrets.
- [ ] **B.** `.env.example` contains a backup copy of the real API key encrypted with Softmax.
- [ ] **C.** `load_dotenv()` refuses to read `.env` unless `.env.example` is identical to `.env`.
- [ ] **D.** `.env.example` is automatically uploaded to OpenRouter to set account spending caps.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read 1 notes that `.env` should be in `.gitignore`, while `.env.example` with placeholder values (no real key) can be safely committed so collaborators know which environment variables to define.
- **Option B (Incorrect):** Real keys must never be committed in any file, and Softmax is not an encryption algorithm.
- **Option C (Incorrect):** `load_dotenv()` does not require `.env.example`.
- **Option D (Incorrect):** `.env.example` is purely local documentation in the repository.

</details>

---

### 50. Question

A developer wants to classify customer support tickets reliably via OpenRouter, ensuring minimal formatting drift and repeatable outputs across runs.

Which configuration choices align with the course lessons? (Select every correct statement)

- [ ] **A.** Set a low `temperature` (e.g., `0.0` to `0.3`) to minimize sampling randomness.
- [ ] **B.** Use a clear `system` (or structured instruction) prompt specifying exact output labels and rules.
- [ ] **C.** Include few-shot examples when edge cases (like polite phrasing hiding high urgency) fail under zero-shot prompting.
- [ ] **D.** Set `temperature` to `1.9` and `max_tokens` to `1` to force creative single-word classifications.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Low temperature produces focused, repeatable classifications.
- **Option B (Correct):** Strong instruction/system prompts restrict outputs to exact labels (e.g., `LOW`, `MEDIUM`, `HIGH`).
- **Option C (Correct):** As demonstrated in `OpenRouter_LLM_Call.ipynb` (Cells 28–30), adding explicit rules and few-shot examples fixes zero-shot edge-case failures (boosting score from 4/5 to 5/5).
- **Option D (Incorrect):** `temperature=1.9` maximizes randomness, and `max_tokens=1` risks truncating multi-token labels (like `MEDIUM` or `NEGATIVE`).

</details>

---
### 51. Question

A script sends a prompt `"Say hello in exactly five words."` to `"openai/gpt-4o-mini"` with `"temperature": 1.8`. On one run it replies in 5 words (`"Hello! How are you today?"`), and on another run described in the Notes it replies in 6 words.

Why can `"temperature": 1.8` cause this variation?

- [ ] **A.** High temperature flattens token probabilities, making non-top-ranked tokens more likely to be sampled and leading to less constrained, more varied phrasing.
- [ ] **B.** High temperature causes OpenRouter to route the request to a different `system` message on every token.
- [ ] **C.** `temperature=1.8` forces `finish_reason` to equal `"length"` after 5 words.
- [ ] **D.** `temperature` is only checked on HTTP `429` retries.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Temperature near `2.0` increases randomness across vocabulary probabilities, which can cause outputs to drift beyond strict formatting/word-count constraints.
- **Option B (Incorrect):** OpenRouter does not alter your `system` message.
- **Option C (Incorrect):** Only `max_tokens` triggers `finish_reason: "length"`.
- **Option D (Incorrect):** `temperature` is evaluated during token generation on normal `200` requests.

</details>

---

### 52. Question

When deploying a Python service that uses `openrouter.ai`, which exception types from `requests.exceptions` correspond to different failure scenarios in Pre-Read 1's `call_openrouter()`?

Match the exception behavior accurately. (Select every correct statement)

- [ ] **A.** `requests.exceptions.HTTPError` is raised by `response.raise_for_status()` when status is `4xx` or `5xx` (such as `401` or `429`).
- [ ] **B.** `requests.exceptions.Timeout` is raised when the server fails to respond within the `timeout` window.
- [ ] **C.** `requests.exceptions.ConnectionError` is raised when the client cannot reach OpenRouter over the network (e.g., offline or DNS failure).
- [ ] **D.** `requests.exceptions.HTTPError` is raised on status `200` whenever `finish_reason` is `"length"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `response.raise_for_status()` raises `HTTPError` for 4xx/5xx status codes.
- **Option B (Correct):** Exceeding `timeout=10` raises `Timeout`.
- **Option C (Correct):** Network unreachability raises `ConnectionError`.
- **Option D (Incorrect):** HTTP `200` never triggers `raise_for_status()`, regardless of `finish_reason`.

</details>

---

### 53. Question

In Pre-Read 2, an engineer logs the `401` message returned for an empty key `""` (`"Missing Authentication header"`) versus a bad key `"sk-or-invalid-demo-key"` (`"Invalid or missing API key"`).

How should production code branch on authentication errors?

- [ ] **A.** Branch on `response.status_code == 401` rather than exact error message strings, because OpenRouter's `401` text can vary across missing, malformed, or expired keys.
- [ ] **B.** Branch on exact string equality `error == "Missing Authentication header"` and ignore all other `401` messages.
- [ ] **C.** Treat `"Missing Authentication header"` as a `200` success and read `"choices"`.
- [ ] **D.** Retry `401` errors five times with `time.sleep(2 ** attempt)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read 2 explicitly advises matching on `response.status_code == 401` in program logic and treating the `error.message` text as diagnostic information to log or display.
- **Option B (Incorrect):** Different `401` causes emit slightly different strings (`"No credentials found"`, `"Invalid credentials"`, etc.).
- **Option C (Incorrect):** A `401` body has `"error"`, not `"choices"`.
- **Option D (Incorrect):** Retrying an invalid key without fixing it never succeeds.

</details>

---

### 54. Question

A team uses `"openai/gpt-4o-mini"` in production and receives HTTP `402` from OpenRouter.

What does HTTP `402` indicate according to the Notes, and what resolves it?

- [ ] **A.** Insufficient account credits for a paid model; purchasing/adding credits (or switching to a free model) resolves it and allows `200` responses.
- [ ] **B.** Too many requests in one minute; waiting 1 second resolves it automatically.
- [ ] **C.** Missing `system` role in `messages`; adding a `system` message resolves it.
- [ ] **D.** `max_tokens` exceeded `2.0`; lowering `max_tokens` resolves it.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In the Notes ("Status codes and reading the reply"), `402` occurred on an account with no credits; buying credits resolved it to `200`.
- **Option B (Incorrect):** Rate limiting is HTTP `429`, not `402`.
- **Option C (Incorrect):** `system` messages are optional.
- **Option D (Incorrect):** `max_tokens` is an integer token count (not bounded by `2.0`).

</details>

---

### 55. Question

Suppose a user asks `"Explain photosynthesis in detail."` with `"max_tokens": 15`.

How does the LLM handle the `max_tokens: 15` constraint?

- [ ] **A.** It summarizes the entire explanation concisely so the full thought finishes neatly within 15 tokens.
- [ ] **B.** It generates normally until the 15th output token is reached, then cuts off abruptly (even mid-sentence) and sets `"finish_reason": "length"`.
- [ ] **C.** It ignores `max_tokens` unless `"temperature": 0`.
- [ ] **D.** It truncates the *input* `messages` list to 15 tokens instead of the output.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** As the Notes explicitly warn, the model does *not* shrink its answer to fit `max_tokens`.
- **Option B (Correct):** Generation simply stops at the `max_tokens` ceiling, producing an incomplete reply and `"finish_reason": "length"`.
- **Option C (Incorrect):** `max_tokens` applies independently of `temperature`.
- **Option D (Incorrect):** `max_tokens` caps *completion* (output) tokens, not prompt tokens.

</details>

---

### 56. Question

A junior developer proposes removing the `parse_response_safely()` helper and simply wrapping `data["choices"][0]["message"]["content"]` in a bare `except: pass`.

Why is `parse_response_safely()` (returning `(content, error_message)`) superior engineering practice?

- [ ] **A.** Returning an explicit `(None, reason)` tuple surfaces exactly *which* structural assumption failed (missing `choices` vs missing `message.content`) without silently swallowing errors or crashing with `KeyError`.
- [ ] **B.** `parse_response_safely()` increases the rate limit from 20 requests/minute to 200 requests/minute.
- [ ] **C.** Bare `except: pass` causes `requests.post` to use `GET` instead of `POST`.
- [ ] **D.** `.get()` converts `finish_reason: "length"` into `"stop"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Explicit defensive checks distinguish empty/missing `choices` from missing `content` and return structured diagnostics instead of hiding bugs or crashing.
- **Option B (Incorrect):** Client-side parsing has no effect on OpenRouter's server-side rate limits.
- **Option C (Incorrect):** `except: pass` does not alter HTTP methods.
- **Option D (Incorrect):** `.get()` reads dictionary keys without mutating server metadata.

</details>

---

### 57. Question

Which scenarios justify calling an LLM via Python + OpenRouter instead of manually typing into a browser interface like ChatGPT or Claude.ai? (Select every correct statement)

- [ ] **A.** Building an automated customer-support ticket urgency classifier running over thousands of incoming tickets.
- [ ] **B.** Building a personal flight-booking agent that combines LLM reasoning with external flight APIs.
- [ ] **C.** Integrating an AI writing assistant directly inside a custom web or mobile application backend.
- [ ] **D.** Avoiding the need to ever manage an API key or HTTP request structure.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Automation pipelines require programmatic LLM calls rather than manual copy-paste.
- **Option B (Correct):** Agents require Python code coordinating the LLM with external APIs and tools.
- **Option C (Correct):** Product features embed programmatic OpenRouter calls behind the scenes.
- **Option D (Incorrect):** Calling OpenRouter programmatically *requires* managing API keys and HTTP requests.

</details>

---

### 58. Question

A student compares `call_with_retry` in Pre-Read 1 (`2 ** attempt` for `attempt in range(max_retries)`) versus `call_with_retry` in the Notes (`2 * attempt` for `attempt in range(1, max_retries + 1)`).

How do their wait durations differ when `max_retries=3` and every attempt receives `429`?

- [ ] **A.** Pre-Read 1 waits `1s, 2s, 4s` (true exponential backoff `2^attempt`), whereas the Notes version waits `2s, 4s, 6s` (linear multiples of 2).
- [ ] **B.** Both functions wait `2s, 4s, 8s` identically.
- [ ] **C.** Pre-Read 1 waits `0s, 0s, 0s` and never calls `time.sleep`.
- [ ] **D.** The Notes version waits `2s, 4s, 16s`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `attempt = 0, 1, 2`, `2 ** attempt` yields `1, 2, 4` seconds; for `attempt = 1, 2, 3`, `2 * attempt` yields `2, 4, 6` seconds.
- **Option B (Incorrect):** Exponential `**` and multiplication `*` produce different sequences.
- **Option C (Incorrect):** `2 ** 0` equals `1`, not `0`.
- **Option D (Incorrect):** `2 * 3` equals `6`, not `16`.

</details>

---

### 59. Question

An organization shares a Colab notebook template with 40 trainees. One trainee pastes their real `OPENROUTER_API_KEY` directly into cell 1 as `OPENROUTER_API_KEY = "sk-or-v1-..."` and saves the `.ipynb` to a shared drive.

Why is this risky even if the trainee deletes that cell before emailing the file later?

- [ ] **A.** Any previous version, snapshot, screenshot, or Git commit of the notebook may still contain the plaintext key, and anyone who accessed it already gained direct billing and liability access under the owner's account.
- [ ] **B.** OpenRouter permanently bans any account that stores keys in a string literal once, even offline.
- [ ] **C.** Hardcoding a key turns `Content-Type` into `text/html`.
- [ ] **D.** Python automatically emails `.ipynb` strings to GitHub.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in Pre-Read 2 and Notes, anyone who sees a shared notebook, screenshot, or version history has your key—making you liable for misuse and billed usage—so exposed keys must be treated as compromised and rotated.
- **Option B (Incorrect):** The danger is unauthorized access, misuse liability, and unexpected billing, not an automatic offline ban.
- **Option C (Incorrect):** String literals do not alter HTTP headers.
- **Option D (Incorrect):** Python does not transmit notebooks automatically.

</details>

---

### 60. Question

What is the key conceptual difference between a bare LLM accessed via `/api/v1/chat/completions` and an agent like ChatGPT?

Choose the most accurate explanation from the course materials.

- [ ] **A.** A bare LLM is stateless and predicts the next token from the current input only; an agent is software built around the LLM that manages memory (`messages` history), interfaces, and external tools.
- [ ] **B.** A bare LLM uses `temperature` while ChatGPT does not use neural networks.
- [ ] **C.** An agent sends `GET` requests while a bare LLM uses `DELETE` requests.
- [ ] **D.** ChatGPT runs inside `python-dotenv` without any transformer model.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explain that ChatGPT is an agent built with code around an LLM (handling conversational memory and interface), whereas a raw LLM API call has zero built-in memory.
- **Option B (Incorrect):** ChatGPT runs on transformer LLMs (notes mention its web UI runs around `temperature=0.7`).
- **Option C (Incorrect):** Neither uses `DELETE` for inference.
- **Option D (Incorrect):** `python-dotenv` is solely a local `.env` loader.

</details>

---

### 61. Question

A developer inspects the `usage` block in Cell 4 of `OpenRouter_LLM_Call.ipynb` and notices `"cached_tokens": 0`, `"reasoning_tokens": 0`, `"prompt_tokens": 14`, `"completion_tokens": 7`, `"cost": 6.3e-06`.

Which statement about `"cost"` and `"cost_details"` in this real response is accurate?

- [ ] **A.** Total cost (`6.3e-06` USD) equals `upstream_inference_prompt_cost` (`2.1e-06`) plus `upstream_inference_completions_cost` (`4.2e-06`).
- [ ] **B.** Output tokens (`7` tokens costing `4.2e-06`) were cheaper per token than input tokens (`14` tokens costing `2.1e-06`).
- [ ] **C.** `6.3e-06` means the call cost USD 6.30.
- [ ] **D.** Setting `"temperature": 1.8` doubled `total_tokens` to 42 automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `2.1e-06 + 4.2e-06 = 6.3e-06`, matching `usage["cost"]` in Cell 4's real output.
- **Option B (Incorrect):** `4.2e-06 / 7 = 6e-07` per completion token vs `2.1e-06 / 14 = 1.5e-07` per prompt token—completion tokens were 4× *more* expensive per token, not cheaper.
- **Option C (Incorrect):** `6.3e-06` is `0.0000063` USD, far less than a tenth of a cent.
- **Option D (Incorrect):** `total_tokens` was `14 + 7 = 21`, not 42.

</details>

---

### 62. Question

Suppose an engineering team wants to switch an OpenRouter call from `"openai/gpt-4o-mini"` to a zero-cost community model for unit integration tests.

Which model identifiers from the course files represent valid OpenRouter free-tier options? (Select every correct statement)

- [ ] **A.** `"openrouter/free"` (OpenRouter's auto-router over currently available free models)
- [ ] **B.** `"meta-llama/llama-3.1-8b-instruct:free"`
- [ ] **C.** `"deepseek/deepseek-r1:free"` (when active in the catalog)
- [ ] **D.** `"openai/gpt-4o-mini:free-forever"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-Read 2 introduces `"openrouter/free"` as the durable auto-router over free models.
- **Option B (Correct):** Both Pre-Read 1 and `video_summary.md` cite `"meta-llama/llama-3.1-8b-instruct:free"`.
- **Option C (Correct):** Pre-Read 2 cites `"deepseek/deepseek-r1:free"` as an example `:free` model slug.
- **Option D (Incorrect):** `:free-forever` is not a valid suffix; free slugs use `:free` or `"openrouter/free"`.

</details>

---

### 63. Question

During a high-traffic event, a script logs both `429` errors and occasional `Timeout` errors.

Which design choices make the retry helper safe and production-ready? (Select every correct statement)

- [ ] **A.** Setting an explicit `timeout` (e.g., `timeout=10`) on `requests.post(...)` so stalled connections fail cleanly rather than hanging indefinitely.
- [ ] **B.** Using capped retries (`max_retries`) with increasing wait intervals (`2 ** attempt` or `Retry-After`) for `429` responses.
- [ ] **C.** Immediately aborting on non-retryable client errors such as `400`, `401`, and `404` instead of wasting retries.
- [ ] **D.** Calling `response.json()["choices"]` inside `except requests.exceptions.Timeout:` to extract partial tokens.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Explicit timeouts prevent indefinitely blocked worker threads.
- **Option B (Correct):** Bounded exponential backoff or `Retry-After` prevents hammering the server and avoids infinite loops.
- **Option C (Correct):** `400`, `401`, and `404` require code/config fixes, not retries.
- **Option D (Incorrect):** When `Timeout` is raised, there is no `response` object or JSON body returned.

</details>

---

### 64. Question

A developer builds a customer-support chatbot using a list `messages = [{"role": "system", "content": "..."}]`. Over a 50-turn session, token usage per call keeps climbing until OpenRouter rejects the request.

Why does token usage per call grow continuously across turns, and what causes the eventual failure?

- [ ] **A.** Because the full `messages` history must be resent on every turn, `prompt_tokens` accumulates across turns until the total tokens exceed the model's finite context window.
- [ ] **B.** Because `requests.post` doubles the `temperature` parameter after every turn.
- [ ] **C.** Because OpenRouter allows a maximum of 10 `assistant` entries regardless of token count.
- [ ] **D.** Because `python-dotenv` deletes `OPENROUTER_API_KEY` after 50 requests.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Resending the growing `messages` list on every turn makes input tokens grow cumulatively; as `video_summary.md` explains, long histories must eventually be truncated or summarized to fit the finite context window.
- **Option B (Incorrect):** `requests.post` never mutates `temperature`.
- **Option C (Incorrect):** Limits are token/context-window based (plus rate limits), not a hard 10-message cap.
- **Option D (Incorrect):** `python-dotenv` does not modify `.env` or delete keys.

</details>

---

### 65. Question

Compare the two retry loops shown across the course materials:
1. Pre-Read 1: `for attempt in range(max_retries):`
2. Pre-Read 2: `for attempt in range(max_retries + 1):`

If `max_retries = 3` and every request returns `429`, how many total HTTP POST requests does each implementation send?

- [ ] **A.** Pre-Read 1 sends 3 total POST requests; Pre-Read 2 sends 4 total POST requests (1 initial + 3 retries).
- [ ] **B.** Both send 3 total POST requests.
- [ ] **C.** Pre-Read 1 sends 4 total POST requests; Pre-Read 2 sends 3 total POST requests.
- [ ] **D.** Both send 6 total POST requests.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `range(3)` iterates over `[0, 1, 2]` (3 attempts total), whereas `range(3 + 1)` iterates over `[0, 1, 2, 3]` (4 attempts total: initial attempt `0` plus `3` retries).
- **Option B (Incorrect):** `range(max_retries)` and `range(max_retries + 1)` differ by 1 iteration.
- **Option C (Incorrect):** This reverses the counts.
- **Option D (Incorrect):** Neither loop executes 6 iterations for `max_retries=3`.

</details>

---

### 66. Question

In Pre-Read 2 Section E, 5 rapid requests are fired against a demo server whose rate limit is `3 requests / 5s` with `Retry-After: 2.0`.

Which observed outcome matches the actual output in Pre-Read 2?

- [ ] **A.** Requests 1–3 succeed with 0 retries; Request 4 triggers `429` and sleeps `2.0s` per retry before succeeding; Request 5 succeeds with 0 retries after the window clears.
- [ ] **B.** All 5 requests fail with `401 Unauthorized` because `API_KEY` starts with `sk-or-ratelimit`.
- [ ] **C.** Request 1 triggers `429`, while Requests 2–5 succeed immediately.
- [ ] **D.** `call_with_retry` crashes on Request 4 with `KeyError: 'choices'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read 2's output log shows Requests 1–3 succeeding with `0 retries`, Request 4 hitting `429` (`waiting 2.0s`) and succeeding after 3 retries, and Request 5 succeeding with `0 retries`.
- **Option B (Incorrect):** `sk-or-ratelimit-demo-key` is a valid demo key configured to test rate limiting, not `401`.
- **Option C (Incorrect):** The first 3 requests fall within the `3 requests / 5s` quota.
- **Option D (Incorrect):** `call_with_retry` checks `response.status_code == 200` before indexing `["choices"]`.

</details>

---

### 67. Question

A developer wants to inspect the full structure of an OpenRouter JSON response cleanly in the terminal or notebook during debugging.

Which Python snippet from the Notes formats the parsed JSON with readable 2-space indentation?

- [ ] **A.** `print(json.dumps(response.json(), indent=2))`
- [ ] **B.** `print(json.loads(response, indent=2))`
- [ ] **C.** `print(response.text.indent(2))`
- [ ] **D.** `print(requests.dumps(response.json(), 2))`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the Notes and Notebook Cell 11 use `print(json.dumps(data, indent=2))` to pretty-print the JSON dictionary.
- **Option B (Incorrect):** `json.loads` parses a JSON string and does not accept a `Response` object or `indent=2`.
- **Option C (Incorrect):** Python strings (`str`) have no `.indent()` method.
- **Option D (Incorrect):** `requests` has no `.dumps()` function.

</details>

---

### 68. Question

Which statement accurately contrasts classical ML models (like linear regression `y = 2x` or decision trees) with LLMs in the context of this lesson?

Select the best synthesis based on the Notes.

- [ ] **A.** Classical ML models can be trained cheaply on small local machines, whereas training/hosting a custom LLM costs roughly USD 4,000–5,000/month for Colab GPUs up to ~USD 1M/month at full scale—making OpenRouter API calls vastly more practical for most applications.
- [ ] **B.** Classical ML models require `OPENROUTER_API_KEY`, whereas LLMs run inside scikit-learn without APIs.
- [ ] **C.** Decision trees predict the next token using Softmax over a vocabulary, whereas LLMs use HTTP `GET` requests.
- [ ] **D.** Classical ML models hallucinate at `temperature=0`, whereas LLMs never hallucinate.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Section "Why not just build your own LLM?" in the Notes contrasts cheap classical models (`y = 2x`, decision trees) with expensive LLM training/GPU costs, motivating API consumption via OpenRouter.
- **Option B (Incorrect):** This reverses the tooling and API requirement.
- **Option C (Incorrect):** Next-token Softmax prediction describes LLMs, not decision trees.
- **Option D (Incorrect):** LLMs can hallucinate even at `temperature=0`.

</details>

---

### 69. Question

A developer passes `payload = {"model": "openai/gpt-4o-mini", "temperature": 0.5}` (accidentally forgetting `"messages"`) to OpenRouter.

What HTTP status code and error category does the Notes table report for a missing `"messages"` field?

- [ ] **A.** `400` (`"Input required"`) — fix the payload rather than retrying.
- [ ] **B.** `429` (`"Too many requests"`) — sleep `2 ** attempt` seconds and retry.
- [ ] **C.** `200` (`"OK"`) — OpenRouter supplies `"Hello!"` as a default prompt.
- [ ] **D.** `401` (`"Unauthorized"`) — reload `.env`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes error table specifically documents `400`: `"Input required"` when the payload was missing its `messages`, with remediation `"Fix the payload"`.
- **Option B (Incorrect):** Missing required fields return `400`, not `429`.
- **Option C (Incorrect):** OpenRouter does not invent a default user message.
- **Option D (Incorrect):** Authentication headers are valid, so `401` does not apply.

</details>

---

### 70. Question

Consider a prompt-evaluation workflow like the one in `OpenRouter_LLM_Call.ipynb` (Cells 28–31) where `ask_llm(full_prompt)` is called across a list of `test_cases`.

Which engineering practices from the lesson ensure that this evaluation pipeline does not crash mid-batch? (Select every correct statement)

- [ ] **A.** Handling `429` rate limits (retry after sleep) inside `ask_llm` so rapid consecutive test cases don't crash the loop.
- [ ] **B.** Checking `response.status_code == 200` before indexing `response.json()["choices"]`.
- [ ] **C.** Stripping whitespace with `.strip()` on returned labels before comparing `result == case["expected"]`.
- [ ] **D.** Hardcoding `OPENROUTER_API_KEY` inside the `for case in test_cases:` loop body.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ask_llm` in Cell 17 includes `elif response.status_code == 429:` with `time.sleep(2)` and a retry to survive transient rate limits during batch calls.
- **Option B (Correct):** Checking `status_code == 200` avoids `KeyError` on non-200 error payloads.
- **Option C (Correct):** Cell 28 uses `ask_llm(full_prompt).strip()` so trailing newlines/spaces don't cause false `FAIL` mismatches.
- **Option D (Incorrect):** API keys should be loaded securely once via Colab Secrets or `.env`, never hardcoded in loops.

</details>

---

### 71. Question

Examine Cell 0 of `OpenRouter_LLM_Call.ipynb`:

```python
import os

try:
    from google.colab import userdata
    OPENROUTER_API_KEY = userdata.get("OPENROUTER_API_KEY")
except Exception:
    OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    raise ValueError(
        "OPENROUTER_API_KEY not found. Please add it to your Google Colab Secrets ..."
    )

print("Key loaded:", OPENROUTER_API_KEY[:8] + "...")
```

What happens when this cell runs outside Google Colab on a local machine where `OPENROUTER_API_KEY` is exported in the OS environment as `"sk-or-v1-9988776655"`?

- [ ] **A.** Importing `google.colab` fails and triggers the `except Exception:` block, which retrieves `"sk-or-v1-9988776655"` via `os.environ.get`, and prints `Key loaded: sk-or-v1...`.
- [ ] **B.** Python raises an unhandled `ModuleNotFoundError` because `google.colab` is not installed locally.
- [ ] **C.** `ValueError` is raised even when `os.environ.get("OPENROUTER_API_KEY")` succeeds.
- [ ] **D.** The entire key `"sk-or-v1-9988776655"` is printed to stdout.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `except Exception:` catches the `ModuleNotFoundError` from `google.colab`, falls back to `os.environ.get("OPENROUTER_API_KEY")`, passes `if not OPENROUTER_API_KEY:`, and slices `[:8]` (`"sk-or-v1"`).
- **Option B (Incorrect):** The `try/except Exception:` block explicitly catches the import failure.
- **Option C (Incorrect):** Since `OPENROUTER_API_KEY` is non-empty, `if not OPENROUTER_API_KEY:` is `False`.
- **Option D (Incorrect):** Only the first 8 characters (`OPENROUTER_API_KEY[:8]`) plus `"..."` are printed.

</details>

---

### 72. Question

Look closely at Cells 6, 7, and 8 of `OpenRouter_LLM_Call.ipynb`:

```python
# Cell 6: user sends "What causes seasons on Earth?" -> model answers about axial tilt and orbit.
# Cell 7: payload has ONLY system + {"role": "user", "content": " explain the previous response?"}
# Cell 8: payload has ONLY system + {"role": "user", "content": " yes , clarification of my previous response is needed?"}
```

What did Cell 7 and Cell 8 actually output when executed against OpenRouter, and why?

- [ ] **A.** Cell 7 replied `"I provide brief and direct answers to your questions."` and Cell 8 replied `"Please provide your previous response for clarification."`, proving that each fresh `requests.post` call has zero memory of Cell 6.
- [ ] **B.** Cell 7 explained axial tilt in detail because OpenRouter automatically remembers Cell 6 within the same notebook session.
- [ ] **C.** Cell 7 raised a `400` error because `"explain the previous response?"` started with a leading space.
- [ ] **D.** Cell 8 returned `"Mount Everest is 8,848.86 meters tall."`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As seen in the actual Cell 7 and Cell 8 outputs, the model had no idea what "the previous response" was—because only the `system` message and the single new `user` message were sent.
- **Option B (Incorrect):** OpenRouter has no notebook-session memory; every request is independent.
- **Option C (Incorrect):** Leading spaces in `content` are valid strings and do not trigger `400`.
- **Option D (Incorrect):** Mount Everest appears later in Cells 9–10, not Cell 8.

</details>

---

### 73. Question

Inspect Cell 9 and Cell 10 of `OpenRouter_LLM_Call.ipynb`:

```python
# Cell 9 executed first, setting `first_reply` to the Everest answer.
# Then Cell 10 runs:
messages = [
    {"role": "system", "content": "You are a helpful trivia assistant."},
    {"role": "user", "content": "What is the tallest mountain on Earth?"},
]

messages.append({"role": "assistant", "content": first_reply})
messages.append({"role": "user", "content": "How tall is it, in meters?"})

response = requests.post(url, headers=headers, json={"model": "openai/gpt-4o-mini", "messages": messages})
first_reply = response.json()["choices"][0]["message"]["content"]
print("Turn 1:", first_reply)

response = requests.post(url, headers=headers, json={"model": "openai/gpt-4o-mini", "messages": messages})
second_reply = response.json()["choices"][0]["message"]["content"]
print("Turn 2:", second_reply)
```

Why did Cell 10 print `"Mount Everest is 8,848.86 meters tall."` for BOTH `Turn 1:` and `Turn 2:`?

- [ ] **A.** Cell 10 reused the stale `first_reply` variable from Cell 9 and appended both `"assistant"` and `"How tall is it, in meters?"` *before* sending the first `requests.post`, and then sent the exact same `messages` list twice without appending the new reply.
- [ ] **B.** OpenRouter cached `"Mount Everest is 8,848.86 meters tall."` for 24 hours on `"temperature": 0`.
- [ ] **C.** `messages.append()` only works once per notebook kernel.
- [ ] **D.** The second `requests.post` failed with `429` and returned the previous variable.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 10, `first_reply` already existed in kernel memory from Cell 9! So both API calls inside Cell 10 sent the 4-message list ending with `"How tall is it, in meters?"`, producing the height answer on both `Turn 1` and `Turn 2`.
- **Option B (Incorrect):** No caching caused this; the identical `messages` list was sent in both POST calls.
- **Option C (Incorrect):** `list.append()` works any number of times.
- **Option D (Incorrect):** Both calls succeeded with `200` and queried the same 4-message conversation.

</details>

---

### 74. Question

Look at Cell 13 of `OpenRouter_LLM_Call.ipynb`:

```python
def extract_reply(response_json):
    """Safely extract the assistant's reply text from an OpenRouter response."""
    choices = response_json.get("choices")
    if not choices:
        return None
    return choices[0].get("message", {}).get("content")
```

What does `extract_reply(response_json)` return when passed `{"error": {"message": "Missing Authentication header", "code": 401}}` vs `{"choices": [{"message": {}}]}`?

- [ ] **A.** Returns `None` in both cases without raising a `KeyError`.
- [ ] **B.** Raises `KeyError` on the `401` dict and returns `{}` on the second dict.
- [ ] **C.** Returns `"Missing Authentication header"` on the first dict and `None` on the second.
- [ ] **D.** Raises `IndexError` on both dicts.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On the `401` dict, `response_json.get("choices")` is `None`, so `if not choices:` returns `None`. On `{"choices": [{"message": {}}]}`, `choices[0].get("message", {}).get("content")` returns `None`.
- **Option B (Incorrect):** `.get()` avoids `KeyError` in both cases.
- **Option C (Incorrect):** `extract_reply` never inspects `"error"`.
- **Option D (Incorrect):** On empty `"choices": []`, `if not choices:` returns `None` before indexing `choices[0]`.

</details>

---

### 75. Question

Examine Cell 14 of `OpenRouter_LLM_Call.ipynb`:

```python
bad_headers = {
    "Authorization": "Bearer sk-this-is-not-a-real-key",
    "Content-Type": "application/json",
}
response = requests.post(url, headers=bad_headers, json={
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello"}],
})
print("Status code:", response.status_code)
print(response.json())
```

What was the exact printed output of Cell 14?

- [ ] **A.** `Status code: 401` and `{'error': {'message': 'Missing Authentication header', 'code': 401}}`
- [ ] **B.** `Status code: 404` and `{'error': {'message': 'Model not found', 'code': 404}}`
- [ ] **C.** `Status code: 200` and `{'choices': [{'message': {'content': 'Hello!'}}]}`
- [ ] **D.** `Status code: 429` and `{'error': {'message': 'Rate limit exceeded', 'code': 429}}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 14's captured output is literally `Status code: 401` followed by `{'error': {'message': 'Missing Authentication header', 'code': 401}}` (also noted in the Notes table for fake `sk-` keys).
- **Option B (Incorrect):** The URL and model are valid; the fake key causes `401`, not `404`.
- **Option C (Incorrect):** A fake key cannot authenticate to return `200`.
- **Option D (Incorrect):** No rate limit occurred; authentication failed first.

</details>

---
### 76. Question

Trace Cell 15 of `OpenRouter_LLM_Call.ipynb`:

```python
def call_with_retry(payload, max_retries=3):
    for attempt in range(max_retries):
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()
        if response.status_code == 429:
            wait_seconds = 2 ** attempt
            print(f"Rate limited. Waiting {wait_seconds}s before retry {attempt + 1}/{max_retries}...")
            time.sleep(wait_seconds)
            continue
        print(f"Request failed with status {response.status_code}: {response.text}")
        return None
    print("Max retries exceeded.")
    return None
```

Suppose `requests.post` returns `429` on the 1st call, `429` on the 2nd call, and `200` on the 3rd call (`max_retries=3`).

What exact messages are printed and what does `call_with_retry(payload)` return?

- [ ] **A.** Prints `"Rate limited. Waiting 1s before retry 1/3..."`, then `"Rate limited. Waiting 2s before retry 2/3..."`, and returns `response.json()` from the 3rd call.
- [ ] **B.** Prints `"Rate limited. Waiting 2s before retry 1/3..."`, then `"Rate limited. Waiting 4s before retry 2/3..."`, and returns `None`.
- [ ] **C.** Prints `"Max retries exceeded."` and returns `None`.
- [ ] **D.** Prints `"Rate limited. Waiting 1s before retry 1/3..."` once, then fails immediately with `None`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `attempt=0` (429): `2 ** 0 = 1s` (`retry 1/3`). At `attempt=1` (429): `2 ** 1 = 2s` (`retry 2/3`). At `attempt=2` (200): returns `response.json()` immediately.
- **Option B (Incorrect):** `2 ** 0` is `1`, not `2`, and the 3rd call (`attempt=2`) succeeds rather than returning `None`.
- **Option C (Incorrect):** `Max retries exceeded.` only prints if all 3 attempts (`0, 1, 2`) return `429`.
- **Option D (Incorrect):** The second `429` triggers a second sleep (`2s`) and continues to `attempt=2`.

</details>

---

### 77. Question

Look at Cell 16 of `OpenRouter_LLM_Call.ipynb`, which executes `call_with_retry(payload)` right after Cell 14:

```python
# Cell 12 defined payload with "max_tokens": 15 and "Explain photosynthesis in detail."
# Cell 16 runs:
call_with_retry(payload)
```

Why did Cell 16's output show `'finish_reason': 'length'` and `'completion_tokens': 15`?

- [ ] **A.** `payload` in notebook memory still held the `"max_tokens": 15` dictionary from Cell 12, and Cell 16 succeeded on its first try with `200`.
- [ ] **B.** `call_with_retry` automatically forces `"max_tokens": 15` on every retry.
- [ ] **C.** Cell 16 used `bad_headers` from Cell 14 and received `401`.
- [ ] **D.** `2 ** attempt` limits completion tokens to `15`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Notebook variables persist across cells: `payload` remained `{"model": "openai/gpt-4o-mini", "messages": [...], "max_tokens": 15}` from Cell 12, and `headers` (defined in Cell 2) remained valid (`bad_headers` in Cell 14 used a separate variable name).
- **Option B (Incorrect):** `call_with_retry` forwards `payload` unchanged.
- **Option C (Incorrect):** Cell 14 assigned `bad_headers`, leaving `headers` intact for Cell 15/16.
- **Option D (Incorrect):** `2 ** attempt` controls `time.sleep` seconds, not token count.

</details>

---

### 78. Question

Inspect `ask_llm` in Cell 17 of `OpenRouter_LLM_Call.ipynb`:

```python
def ask_llm(user_message, system_message=None, model="openai/gpt-4o-mini", temperature=0.7):
    headers = {"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json"}
    messages = []
    if system_message:
        messages.append({"role": "system", "content": system_message})
    messages.append({"role": "user", "content": user_message})
    payload = {"model": model, "messages": messages, "temperature": temperature}
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        data = response.json()
        return data["choices"][0]["message"]["content"]
    elif response.status_code == 429:
        print("Rate limited, retrying once after 2s...")
        time.sleep(2)
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"]
        print(f"Retry also failed: {response.status_code}")
        return None
    else:
        print(f"Request failed: {response.status_code} - {response.text}")
        return None
```

Which statements accurately describe `ask_llm`'s behavior? (Select every correct statement)

- [ ] **A.** When `system_message` is `None` (default), `payload["messages"]` contains exactly 1 dictionary (the `user` message).
- [ ] **B.** When `system_message` is a non-empty string, `payload["messages"]` contains 2 dictionaries (`system` first, then `user`).
- [ ] **C.** On HTTP `429`, `ask_llm` performs at most 1 retry after sleeping 2 seconds, returning `None` if the retry also fails.
- [ ] **D.** Calling `ask_llm(prompt)` multiple times automatically remembers earlier calls in a global `messages` list.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `messages = []` only appends the `system` dict if `system_message` is truthy, leaving length 1 otherwise.
- **Option B (Correct):** When `system_message` is non-empty, `system` is appended first, followed by `user`.
- **Option C (Correct):** The `elif response.status_code == 429:` branch sleeps 2s and makes one second `requests.post` call; if not `200`, it returns `None`.
- **Option D (Incorrect):** `messages` is created fresh inside `ask_llm` on every call; it is completely stateless across calls.

</details>

---

### 79. Question

Suppose `ask_llm` from Cell 17 fails with HTTP `429` on both the initial attempt and the 1 retry, returning `None`. Then Cell 28 calls:

```python
def classify_urgency(ticket_text, prompt_template):
    full_prompt = prompt_template.format(ticket=ticket_text)
    return ask_llm(full_prompt).strip()
```

What Python exception occurs inside `classify_urgency` if `ask_llm(...)` returns `None`?

- [ ] **A.** `AttributeError: 'NoneType' object has no attribute 'strip'`
- [ ] **B.** `KeyError: 'choices'`
- [ ] **C.** `TypeError: format() missing 1 required positional argument`
- [ ] **D.** `ValueError: empty string`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `ask_llm` returns `None` on failure and `classify_urgency` immediately chains `.strip()`, Python raises `AttributeError` on `None.strip()`.
- **Option B (Incorrect):** `ask_llm` checks `status_code == 200` before indexing `"choices"`.
- **Option C (Incorrect):** `full_prompt` formatted fine before calling `ask_llm`.
- **Option D (Incorrect):** `None` has no `.strip()` method, so `AttributeError` is raised before any value check.

</details>

---

### 80. Question

In Cell 18 of `OpenRouter_LLM_Call.ipynb`, `weak_prompt` and `strong_prompt` are tested on the same spam email:

- `weak_prompt = "Is this email spam? 'Congratulations! You've won a $1000 gift card, click here now!!!'"`
- `strong_prompt = """You are a spam-detection assistant for an email client.\nClassify the following email as SPAM or NOT_SPAM. Respond with only the label.\n..."""`

What practical difference did the notebook output show between `weak_prompt` and `strong_prompt`?

- [ ] **A.** `weak_prompt` produced a verbose multi-bullet explanation (`"Yes, that email is likely spam..."`), whereas `strong_prompt` returned the exact machine-parseable label `"SPAM"`.
- [ ] **B.** `weak_prompt` returned `"NOT_SPAM"`, whereas `strong_prompt` returned HTTP `400`.
- [ ] **C.** Both prompts produced identical 4-bullet paragraphs.
- [ ] **D.** `strong_prompt` failed with `finish_reason: "length"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 18's output shows `weak_prompt` generating a multi-paragraph numbered breakdown, while `strong_prompt` (with persona, explicit classes `SPAM`/`NOT_SPAM`, and `"Respond with only the label."`) produced simply `"SPAM"`.
- **Option B (Incorrect):** `weak_prompt` identified it as spam too, just verbosely; `strong_prompt` succeeded with `200`.
- **Option C (Incorrect):** Only `weak_prompt` produced the 4-point explanation.
- **Option D (Incorrect):** `"SPAM"` is 1–2 tokens, nowhere near truncation.

</details>

---

### 81. Question

Look at Cells 20 and 21 (and Cells 29 and 30) in `OpenRouter_LLM_Call.ipynb` for classifying support ticket urgency:

```python
Ticket: "Just a heads up, we're evaluating a couple of other vendors for next quarter. No rush on this, take your time."
```

Why did the zero-shot template score `4/5` (`FAIL` on this ticket, predicting `LOW` instead of `HIGH`), whereas the few-shot template scored `5/5`?

- [ ] **A.** The polite, unhurried tone fooled the zero-shot classifier into predicting `LOW`, whereas the revised template added the explicit business rule (`any mention of considering a competitor or vendor switch is automatically HIGH, regardless of tone`) plus labeled examples.
- [ ] **B.** The zero-shot template used `temperature=2.0` while the few-shot template used `max_tokens=1`.
- [ ] **C.** Zero-shot templates only support `POSITIVE`/`NEGATIVE` labels, not `LOW`/`MEDIUM`/`HIGH`.
- [ ] **D.** The few-shot template sent 5 `system` messages in a single payload.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cells 20–21 and 29–30, the ticket's calm phrasing (`"No rush on this, take your time"`) masked churn risk (`evaluating a couple of other vendors`). Adding the domain rule and 3 labeled examples flipped the prediction from `LOW` to `HIGH`, raising accuracy from `4/5` to `5/5`.
- **Option B (Incorrect):** Both used `ask_llm` with default `temperature=0.7` and no `max_tokens`.
- **Option C (Incorrect):** The zero-shot prompt got 4 out of 5 `LOW`/`MEDIUM`/`HIGH` cases right.
- **Option D (Incorrect):** `ask_llm(full_prompt)` sent a single `user` message containing the formatted prompt.

</details>

---

### 82. Question

Inspect Cell 22 of `OpenRouter_LLM_Call.ipynb`:

```python
question = "Why does my code throw a KeyError when I access a dictionary?"
casual_role = "You are a friendly, encouraging coding buddy explaining things to a total beginner."
expert_role = "You are a terse senior backend engineer doing a rapid-fire code review. No pleasantries."

casual_reply = ask_llm(question, system_message=casual_role)
expert_reply = ask_llm(question, system_message=expert_role)
```

How did the outputs of `casual_reply` and `expert_reply` compare when executed in the notebook?

- [ ] **A.** Both answered the same technical question accurately, but `casual_reply` was a long, warm tutorial with markdown sections, code examples, and an emoji, whereas `expert_reply` was a concise 2-sentence answer with no pleasantries.
- [ ] **B.** `expert_reply` raised a `KeyError` in Python because it used a `system_message`.
- [ ] **C.** `casual_reply` refused to answer because `"beginner"` triggers safety filters.
- [ ] **D.** Both returned identical word-for-word responses because `question` was identical.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 22's actual output demonstrates how `system_message` transforms tone and length: `casual_reply` spanned ~45 lines with friendly encouragement (`"Great question!"`, `"😊"`), while `expert_reply` was 2 crisp sentences.
- **Option B (Incorrect):** Passing `system_message` works cleanly and is a standard parameter of `ask_llm`.
- **Option C (Incorrect):** `casual_reply` gave a helpful beginner-friendly explanation.
- **Option D (Incorrect):** System personas directly alter style, length, and tone.

</details>

---

### 83. Question

Examine Cells 23–26 of `OpenRouter_LLM_Call.ipynb`:

```python
# Cell 23 (direct_prompt, temperature=0.1):
# "A store had 120 apples. They sold 35% in the morning and then 40 more in the afternoon.
#  How many apples are left? Respond with only the final number."
# Actual Cell 23 output: 45

# Cell 26 (cot_prompt, temperature=0.7):
# "Think through this step by step, showing each calculation, then give your final answer
#  on a new line starting with 'Final answer:'."
# Actual Cell 26 output: Final answer: 38
```

What did Cells 23–26 demonstrate about direct prompting versus Chain-of-Thought (CoT) prompting?

- [ ] **A.** Even at `temperature=0.1`, forcing the model to jump straight to `"only the final number"` produced the wrong answer (`45`), whereas step-by-step reasoning (`cot_prompt`, even at `temperature=0.7`) computed `120 × 0.35 = 42`, `120 - 42 = 78`, `78 - 40 = 38` correctly.
- [ ] **B.** `temperature=0.1` always causes arithmetic errors, while `temperature=0.7` automatically enables a Python calculator inside OpenRouter.
- [ ] **C.** `45` was actually the correct arithmetic result, and `38` was a hallucination.
- [ ] **D.** `direct_prompt` failed because `120 * 0.35` cannot be computed by GPT-4o mini.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cells 24–25 verify in Python that `120 * 0.35 = 42.0` and `120 - 42 - 40 = 38`. Forcing direct output without intermediate tokens yielded `45`, while Chain-of-Thought (`cot_prompt`) let the model generate intermediate arithmetic steps and reach `38`.
- **Option B (Incorrect):** OpenRouter does not run a Python calculator behind `cot_prompt`; generating intermediate tokens improves transformer reasoning.
- **Option C (Incorrect):** `120 - 42 - 40 = 38`, not `45`.
- **Option D (Incorrect):** GPT-4o mini computed it accurately once allowed to reason step by step.

</details>

---

### 84. Question

In Cell 31 of `OpenRouter_LLM_Call.ipynb`, students are given a skeleton exercise for sentiment classification with 5 `test_cases`, including:
`{"review": "Oh WONDERFUL, another product that stopped working after a week. Just what I needed.", "expected": "NEGATIVE"}`
and
`{"review": "It's fine, does what it says, nothing special either way.", "expected": "MIXED"}`

Which lines correctly complete the blanks in `classify_review` and the baseline loop of Cell 31?

```python
def classify_review(review_text, prompt_template):
    full_prompt = __1__.format(review=__2__)
    return ask_llm(full_prompt).strip()

for case in test_cases:
    result = __3__
```

- [ ] **A.** `__1__ = prompt_template`, `__2__ = review_text`, `__3__ = classify_review(case["review"], zero_shot_template)`
- [ ] **B.** `__1__ = review_text`, `__2__ = prompt_template`, `__3__ = ask_llm(case["expected"])`
- [ ] **C.** `__1__ = test_cases`, `__2__ = zero_shot_template`, `__3__ = case["expected"].strip()`
- [ ] **D.** `__1__ = ask_llm`, `__2__ = review_text`, `__3__ = prompt_template.format(case)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mirroring `classify_urgency` in Cell 28–29, `prompt_template.format(review=review_text)` substitutes `{review}` inside `zero_shot_template`, and the loop invokes `classify_review(case["review"], zero_shot_template)`.
- **Option B (Incorrect):** `review_text` has no `{review}` placeholder, and passing `case["expected"]` would send the ground-truth label instead of the review.
- **Option C (Incorrect):** `test_cases` is a Python `list`, which has no `.format()` method.
- **Option D (Incorrect):** `ask_llm` is a function, not a string template with `.format()`.

</details>

---

### 85. Question

Look at Cell 27 of `OpenRouter_LLM_Call.ipynb`:

```python
simple_cot_prompt = """A train travels 60 km in the first hour and then increases its speed
by 20 km/h for the next 2 hours. What is the total distance traveled?

Let's think step by step."""

print(ask_llm(simple_cot_prompt))
```

What pattern did Cell 27 add to trigger step-by-step reasoning, and what final distance did the model compute?

- [ ] **A.** Appending `"Let's think step by step."` triggered CoT breakdown (`60 km + (60 + 20) × 2 = 220 km`).
- [ ] **B.** Setting `temperature=0` forced the model to output `"220"` with zero explanation.
- [ ] **C.** It added a `system` message `"You are a train conductor"`, yielding `140 km`.
- [ ] **D.** It used `max_tokens=15`, cutting off before the calculation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Zero-shot CoT cue `"Let's think step by step."` led the model to compute hour 1 = `60 km`, new speed = `80 km/h`, next 2 hours = `160 km`, total = `220 km`.
- **Option B (Incorrect):** `ask_llm` defaulted to `temperature=0.7` and printed full step-by-step text.
- **Option C (Incorrect):** No `system_message` was passed, and `140 km` is wrong (`60 + 80×2 = 220`).
- **Option D (Incorrect):** No `max_tokens` limit was passed.

</details>

---

### 86. Question

Trace Pre-Read 1's `parse_response_safely`:

```python
def parse_response_safely(response_json):
    choices = response_json.get("choices", [])
    if not choices:
        return None, "No choices returned in response"
    content = choices[0].get("message", {}).get("content")
    if content is None:
        return None, "Response missing message content"
    return content, None
```

What does `parse_response_safely({"choices": [{"message": {"role": "assistant", "content": ""}}]})` return?

- [ ] **A.** `("", None)` because `""` is not `None`.
- [ ] **B.** `(None, "Response missing message content")` because `""` is falsy.
- [ ] **C.** `(None, "No choices returned in response")`.
- [ ] **D.** Raises `ValueError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Notice line 5 checks `if content is None:` (identity check against `None`, NOT `if not content:`). Since `""` is a string and not `None`, it returns `("", None)`.
- **Option B (Incorrect):** `if content is None:` evaluates to `False` when `content == ""`.
- **Option C (Incorrect):** `choices` contains 1 dict, so `not choices` is `False`.
- **Option D (Incorrect):** No exception is raised.

</details>

---

### 87. Question

Trace Pre-Read 1's `call_openrouter`:

```python
def call_openrouter(payload, api_key, max_retries=3):
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}"}

    for attempt in range(max_retries):
        try:
            response = requests.post(url, json=payload, headers=headers, timeout=10)
            response.raise_for_status()
            return response.json(), None
        except requests.exceptions.HTTPError as e:
            status = e.response.status_code
            if status == 429:
                wait_time = 2 ** attempt
                time.sleep(wait_time)
                continue
            return None, f"HTTP error {status}: {e}"
        except requests.exceptions.Timeout:
            return None, "Request timed out"
        except requests.exceptions.ConnectionError:
            return None, "Connection error - could not reach OpenRouter"
    return None, f"Max retries ({max_retries}) exceeded due to rate limiting"
```

What does `call_openrouter(payload, key, max_retries=3)` return if Attempt 1 raises `HTTPError` with status `503`?

- [ ] **A.** Immediately returns `(None, "HTTP error 503: ...")` after 1 POST call and 0 sleeps.
- [ ] **B.** Sleeps `1s`, `2s`, `4s` before returning `"Max retries (3) exceeded..."`.
- [ ] **C.** Sleeps `1s` once and retries Attempt 2.
- [ ] **D.** Raises an unhandled `HTTPError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Inside `except HTTPError`, only `status == 429` enters the sleep-and-`continue` branch; any other status (`503`, `500`, `400`, `401`) immediately hits `return None, f"HTTP error {status}: {e}"`.
- **Option B (Incorrect):** Backoff retries in this function apply strictly to `status == 429`.
- **Option C (Incorrect):** `503 != 429`, so it returns immediately without sleeping.
- **Option D (Incorrect):** `HTTPError` is caught by the `except` block.

</details>

---

### 88. Question

Look closely at the headers in Pre-Read 1's `call_openrouter` (`headers = {"Authorization": f"Bearer {api_key}"}`) versus Pre-Read 2 and Notebook Cell 2 (`"Content-Type": "application/json"` included).

Why does `requests.post(url, json=payload, headers=headers)` still send JSON properly even if `"Content-Type": "application/json"` is omitted, while explicitly setting it remains good practice?

- [ ] **A.** Passing `json=payload` to `requests.post` automatically serializes the dict and sets `Content-Type: application/json` by default, though explicitly declaring it makes the header contract transparent.
- [ ] **B.** `requests.post` sends XML unless `"Content-Type"` is included.
- [ ] **C.** `OPENROUTER_API_KEY` automatically injects `"Content-Type"` into HTTP headers.
- [ ] **D.** Without `"Content-Type": "application/json"`, `requests.post` converts the call into `GET`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The `json=` parameter of `requests.post` handles JSON serialization and default `Content-Type: application/json` header generation, while explicitly listing `"Content-Type": "application/json"` documents the contract clearly.
- **Option B (Incorrect):** `requests` never uses XML for `json=payload`.
- **Option C (Incorrect):** API keys do not alter MIME headers.
- **Option D (Incorrect):** `requests.post` always uses `POST`.

</details>

---

### 89. Question

Compare `for attempt in range(max_retries):` (Pre-Read 1 & Notebook Cell 15) against `for attempt in range(max_retries + 1):` (Pre-Read 2 Section E) when `max_retries=2` and the server returns `429` on the first 2 calls and `200` on the 3rd call.

Which function succeeds on the 3rd call, and which gives up after 2 attempts?

- [ ] **A.** Pre-Read 2 (`range(max_retries + 1)` -> `0, 1, 2`) reaches the 3rd call and succeeds; Pre-Read 1 (`range(max_retries)` -> `0, 1`) exhausts its loop after 2 calls and returns max-retries-exceeded failure.
- [ ] **B.** Both succeed on the 3rd call.
- [ ] **C.** Pre-Read 1 succeeds on the 3rd call, while Pre-Read 2 fails after 2 calls.
- [ ] **D.** Both fail on the 1st call.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `range(2)` only executes indices `0` and `1` (2 total tries), whereas `range(2 + 1)` executes `0, 1, 2` (1 initial try + 2 retries = 3 total tries).
- **Option B (Incorrect):** `range(2)` stops after 2 calls.
- **Option C (Incorrect):** `range(3)` has 1 more iteration than `range(2)`.
- **Option D (Incorrect):** Both handle `429` inside the loop.

</details>

---

### 90. Question

In Cell 15 of `OpenRouter_LLM_Call.ipynb`, `call_with_retry(payload, max_retries=3)` runs when all 3 attempts return `429`.

Notice an inefficiency in Cell 15's loop: does `time.sleep(wait_seconds)` also execute after the 3rd (final) failed attempt?

- [ ] **A.** Yes — at `attempt = 2`, `response.status_code == 429` executes `time.sleep(4)` and `continue` before the `for` loop exits and prints `"Max retries exceeded."`.
- [ ] **B.** No — an `if attempt < max_retries - 1:` guard skips sleeping on the final iteration.
- [ ] **C.** Yes — it sleeps `8` seconds on `attempt = 2`.
- [ ] **D.** No — `continue` skips `time.sleep` on every iteration.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Looking directly at Cell 15's code, there is no guard checking whether `attempt` is the last iteration, so `attempt=0` sleeps `1s`, `attempt=1` sleeps `2s`, and `attempt=2` sleeps `4s` before the loop ends and returns `None`.
- **Option B (Incorrect):** There is no `if attempt < max_retries - 1:` check in Cell 15.
- **Option C (Incorrect):** `2 ** 2 = 4`, not `8`.
- **Option D (Incorrect):** `continue` appears *after* `time.sleep(wait_seconds)`.

</details>

---

### 91. Question

Look at Cell 11 of `OpenRouter_LLM_Call.ipynb`:

```python
response = requests.post(url, headers=headers, json={
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Name one moon of Jupiter."}],
})
data = response.json()
```

The actual response JSON contains:
`"usage": {"prompt_tokens": 13, "completion_tokens": 7, "total_tokens": 20, "cost": 6.15e-06, "cost_details": {"upstream_inference_cost": 6.15e-06, "upstream_inference_prompt_cost": 1.95e-06, "upstream_inference_completions_cost": 4.2e-06}}`

Which Python expression extracts `"One moon of Jupiter is Europa."` and which extracts `6.15e-06`?

- [ ] **A.** `data["choices"][0]["message"]["content"]` and `data["usage"]["cost"]`
- [ ] **B.** `data["message"]["content"]` and `data["cost"]`
- [ ] **C.** `data["choices"]["message"]["content"]` and `data["usage"]["total_tokens"]`
- [ ] **D.** `data[0]["choices"]["content"]` and `data["cost_details"]["cost"]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"choices"` is a list of dicts (`[0] -> ["message"] -> ["content"]`), and `"cost"` sits directly inside `data["usage"]`.
- **Option B (Incorrect):** Neither `"message"` nor `"cost"` is a top-level key in `data`.
- **Option C (Incorrect):** `"choices"` is a list, so indexing with string `"message"` raises `TypeError: list indices must be integers or slices, not str`.
- **Option D (Incorrect):** `data` is a dict, not a list, so `data[0]` raises `KeyError: 0`.

</details>

---

### 92. Question

Suppose you inspect Cell 2 of `OpenRouter_LLM_Call.ipynb`:

```python
payload = {
    "model": "openai/gpt-4o-mini",
    "messages": [
        {"role": "user", "content": "Say hello in exactly five words."}
    ],
    "temperature": 1.8,
}
```

And Cell 4 prints `data['choices'][0]['message']`:
`{'role': 'assistant', 'content': 'Hello! How are you today?', 'refusal': None, 'reasoning': None}`

Which fields appear inside `message` in Cell 4's actual OpenRouter response? (Select every correct statement)

- [ ] **A.** `'role': 'assistant'`
- [ ] **B.** `'content': 'Hello! How are you today?'`
- [ ] **C.** `'refusal': None` and `'reasoning': None`
- [ ] **D.** `'temperature': 1.8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The response message carries `'role': 'assistant'`.
- **Option B (Correct):** `'content'` holds the generated text `'Hello! How are you today?'`.
- **Option C (Correct):** OpenRouter's response JSON in Cell 4 (and Cell 11 and Cell 16) includes `'refusal': None` and `'reasoning': None`.
- **Option D (Incorrect):** `temperature` is a request payload field, not echoed inside `choices[0]['message']`.

</details>

---

### 93. Question

Look at Cell 29 and Cell 30 of `OpenRouter_LLM_Call.ipynb`:

```python
correct = 0
for case in test_cases:
    result = classify_urgency(case["ticket"], zero_shot_template)
    is_correct = result == case["expected"]
    correct += is_correct
    status = "PASS" if is_correct else "FAIL"
    print(f"[{status}] expected={case['expected']:>6} got={result:>6} | {case['ticket'][:50]}...")
```

Why does `correct += is_correct` work cleanly in Python without writing `if is_correct: correct += 1`?

- [ ] **A.** In Python, `bool` is a subclass of `int`, where `True == 1` and `False == 0`, so adding `is_correct` increments `correct` by `1` on matches and `0` on mismatches.
- [ ] **B.** `classify_urgency` returns an integer `1` or `0` instead of a string.
- [ ] **C.** `==` returns `1` or `0` directly rather than a boolean.
- [ ] **D.** `correct` is a string that concatenates `"True"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Python booleans `True` and `False` behave as `1` and `0` in arithmetic (`correct += True` adds `1`; `correct += False` adds `0`).
- **Option B (Incorrect):** `classify_urgency` returns a stripped string label (`"LOW"`, `"MEDIUM"`, `"HIGH"`).
- **Option C (Incorrect):** `==` returns a `bool` (`True`/`False`).
- **Option D (Incorrect):** `correct` is initialized to integer `0`.

</details>

---

### 94. Question

Consider Pre-Read 2's `call_with_retry`:

```python
def call_with_retry(user_message, max_retries=3):
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {"model": "openrouter/free", "messages": [{"role": "user", "content": user_message}]}

    for attempt in range(max_retries + 1):
        response = requests.post(OPENROUTER_URL, headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"], attempt
        elif response.status_code == 429:
            retry_after = float(response.headers.get("Retry-After", 1))
            time.sleep(retry_after)
        else:
            return f"Unexpected error: {response.status_code}", attempt
    return "Gave up after max retries", max_retries
```

If `response.status_code` is `200` on the very first request (`attempt == 0`), what tuple does `call_with_retry("Hi")` return?

- [ ] **A.** `(content, 0)` — meaning 0 retries were needed.
- [ ] **B.** `(content, 1)` — meaning 1 total HTTP call was made.
- [ ] **C.** `("Gave up after max retries", 3)`.
- [ ] **D.** `(None, 0)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On the first iteration of `range(max_retries + 1)`, `attempt` is `0`. Returning `content, attempt` yields `(content, 0)`, matching Pre-Read 2's printed log `"succeeded after 0 retries"`.
- **Option B (Incorrect):** `attempt` starts at `0`, not `1`.
- **Option C (Incorrect):** That only returns if all `4` attempts fail with `429`.
- **Option D (Incorrect):** On `200`, it extracts and returns the message content string.

</details>

---

### 95. Question

In Cell 9 of `OpenRouter_LLM_Call.ipynb`, `messages` starts with 2 items (`system`, `user`), sends Turn 1, then appends `assistant` and `user`, and sends Turn 2.

If you extend Cell 9 to a 4-turn conversation (4 user questions and 4 assistant replies total), how many dictionaries will be inside `messages` right after appending the 4th `assistant` reply?

- [ ] **A.** `8` dictionaries (`1` system + `4` user + `3` assistant)
- [ ] **B.** `9` dictionaries (`1` system + `4` user + `4` assistant)
- [ ] **C.** `4` dictionaries (`1` per turn)
- [ ] **D.** `2` dictionaries (only the latest exchange)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** After the 4th assistant reply is appended, all 4 assistant replies are present (`1 + 4 + 4 = 9`).
- **Option B (Correct):** Starting with `1` `system` message plus `4` turns × `2` messages (`user` + `assistant`) = `1 + 8 = 9` dictionaries.
- **Option C (Incorrect):** Each turn adds 2 messages (`user` and `assistant`), not 1.
- **Option D (Incorrect):** Multi-turn history appends without overwriting earlier turns.

</details>

---

### 96. Question

Examine the Notes version of `call_with_retry`:

```python
def call_with_retry(payload, max_retries=3):
    for attempt in range(1, max_retries + 1):
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()
        if response.status_code == 429:
            wait_seconds = 2 * attempt
            print(f"Rate limited. Waiting {wait_seconds} seconds...")
            time.sleep(wait_seconds)
        else:
            print(f"Request failed with status {response.status_code}: {response.text}")
            return None
    print("Maximum retries exceeded.")
    return None
```

If `max_retries=3` and the first two calls return `429` while the third call returns `200`, how many total seconds did `time.sleep` pause?

- [ ] **A.** `6` seconds (`2` seconds + `4` seconds)
- [ ] **B.** `3` seconds (`1` second + `2` seconds)
- [ ] **C.** `12` seconds (`2` seconds + `4` seconds + `6` seconds)
- [ ] **D.** `0` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `attempt=1` (`429`): waits `2 * 1 = 2s`. At `attempt=2` (`429`): waits `2 * 2 = 4s`. At `attempt=3` (`200`): returns immediately without sleeping. Total = `2 + 4 = 6` seconds.
- **Option B (Incorrect):** `1 + 2 = 3s` corresponds to `2 ** attempt` starting at `attempt=0`, not `2 * attempt` starting at `attempt=1`.
- **Option C (Incorrect):** The 3rd attempt returned `200`, so the `6s` sleep never ran.
- **Option D (Incorrect):** Two `429` responses triggered two sleeps.

</details>

---

### 97. Question

Look at Cell 18's `strong_prompt`, Cell 19's `zero_shot_prompt`, and Cell 21's `few_shot` prompt in `OpenRouter_LLM_Call.ipynb`.

What prompt design element do Cell 18 and Cell 19 share that reduces downstream parsing failures?

- [ ] **A.** Both explicitly instruct `"Respond with only the label."` and enumerate the allowed label strings (`SPAM` / `NOT_SPAM` or `POSITIVE` / `NEGATIVE` / `NEUTRAL`).
- [ ] **B.** Both set `"max_tokens": 1` in `ask_llm`.
- [ ] **C.** Both omit `"user"` messages and send only `"system"` messages.
- [ ] **D.** Both set `"temperature": 2.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Constraining the exact label set and instructing `"Respond with only the label."` prevents conversational fluff so `.strip()` yields clean exact-match labels.
- **Option B (Incorrect):** Neither passed `max_tokens`.
- **Option C (Incorrect):** `ask_llm(prompt)` puts the prompt in the `user` role.
- **Option D (Incorrect):** `ask_llm` defaulted to `temperature=0.7`.

</details>

---

### 98. Question

In Cell 0 of `OpenRouter_LLM_Call.ipynb`, what happens if neither Google Colab `userdata` nor `os.environ` has `OPENROUTER_API_KEY` defined?

Trace the exact control flow of Cell 0.

- [ ] **A.** `OPENROUTER_API_KEY` becomes `None`, and `if not OPENROUTER_API_KEY:` immediately raises a `ValueError` instructing the user to add the secret.
- [ ] **B.** `requests.post` sends `"Bearer None"` to OpenRouter and triggers `401`.
- [ ] **C.** Python silently creates an empty `.env` file.
- [ ] **D.** `print("Key loaded:", ...)` prints `"Key loaded: None..."`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When `userdata` fails/is missing, `os.environ.get("OPENROUTER_API_KEY")` returns `None`, so `if not OPENROUTER_API_KEY:` evaluates `True` and raises `ValueError` before `print(...)` ever runs.
- **Option B (Incorrect):** Cell 0 fails fast with `ValueError` before any HTTP request is constructed.
- **Option C (Incorrect):** Cell 0 does not touch `.env` files.
- **Option D (Incorrect):** Execution halts at `raise ValueError(...)`.

</details>

---

### 99. Question

Suppose a student modifies Pre-Read 2's `call_llm(api_key, user_message)` so that instead of checking `if response.status_code == 200:`, it runs `return response.json()["choices"][0]["message"]["content"]` unconditionally.

Which inputs will cause this modified function to crash with an unhandled `KeyError`? (Select every correct statement)

- [ ] **A.** `api_key = ""` (causing HTTP `401` with `{"error": ...}`)
- [ ] **B.** `api_key = "sk-or-invalid-demo-key"` (causing HTTP `401` with `{"error": ...}`)
- [ ] **C.** Exceeding the 20 requests/minute free-tier limit (causing HTTP `429` with `{"error": ...}`)
- [ ] **D.** Passing a valid key and valid payload when the server returns HTTP `200` with `"choices"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `401` returns an `"error"` JSON object lacking `"choices"`, raising `KeyError`.
- **Option B (Correct):** Invalid keys also return `401` with `"error"` instead of `"choices"`, raising `KeyError`.
- **Option C (Correct):** `429` returns an `"error"` JSON object lacking `"choices"`, raising `KeyError`.
- **Option D (Incorrect):** HTTP `200` responses include `"choices"`, so indexing succeeds.

</details>

---

### 100. Question

Look at Cell 29 and Cell 30 of `OpenRouter_LLM_Call.ipynb` where `test_cases` has 5 items.

How many total HTTP `POST` requests to OpenRouter were executed across Cell 29 (`zero_shot_template`) and Cell 30 (`few_shot_template`) combined, assuming zero `429` retries?

- [ ] **A.** `10` requests (`5` in Cell 29 + `5` in Cell 30)
- [ ] **B.** `2` requests (`1` batch request per cell)
- [ ] **C.** `5` requests (`test_cases` is shared so Cell 30 skips execution)
- [ ] **D.** `15` requests

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both Cell 29 and Cell 30 loop over all 5 items in `test_cases`, calling `classify_urgency` -> `ask_llm` once per case (`5 + 5 = 10` HTTP POST calls).
- **Option B (Incorrect):** `ask_llm` sends 1 request per `test_case`, not a batch payload.
- **Option C (Incorrect):** Cell 30 re-evaluates every case using `few_shot_template`.
- **Option D (Incorrect):** Only 2 loops of 5 cases run (`10` calls), not 3 loops.

</details>

---
### 101. Question

A multi-turn chatbot starts with `1` `system` message and `1` `user` message on Turn 1 (`2` messages sent). Before each subsequent turn, the client appends `1` `assistant` reply and `1` new `user` question.

How many total message dictionaries are transmitted across all API payloads combined during a 5-turn conversation (Turn 1 through Turn 5)?

- [ ] **A.** `10` messages
- [ ] **B.** `25` messages
- [ ] **C.** `30` messages
- [ ] **D.** `15` messages

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `10` is only the length of `messages` sent on Turn 5 alone, not the cumulative sum across all 5 calls.
- **Option B (Incorrect):** `5 × 5 = 25` misses the initial `system` message present in every call (`2k`, not `2k - 1`).
- **Option C (Correct):** Turn `k` sends `2k` messages (`k=1→2`, `k=2→4`, `k=3→6`, `k=4→8`, `k=5→10`). Summing `∑ 2k` for `k=1..5` gives `2 + 4 + 6 + 8 + 10 = 30` message dictionaries transmitted.
- **Option D (Incorrect):** `15` sums `1 + 2 + 3 + 4 + 5`, forgetting that each turn adds 2 messages.

</details>

---

### 102. Question

From the real OpenRouter response in Cell 4 and Cell 11 of `OpenRouter_LLM_Call.ipynb`:
- Cell 11: `prompt_tokens = 13`, `upstream_inference_prompt_cost = 1.95e-06` USD
- Cell 11: `completion_tokens = 7`, `upstream_inference_completions_cost = 4.2e-06` USD

What are the implied per-million input and output token prices for `"openai/gpt-4o-mini"` in that notebook run?

- [ ] **A.** `USD 0.15` per 1M input tokens and `USD 0.60` per 1M output tokens
- [ ] **B.** `USD 1.50` per 1M input tokens and `USD 6.00` per 1M output tokens
- [ ] **C.** `USD 0.195` per 1M input tokens and `USD 0.42` per 1M output tokens
- [ ] **D.** `USD 0.60` per 1M input tokens and `USD 0.15` per 1M output tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Input rate = `(1.95e-06 / 13) × 1,000,000 = 1.5e-07 × 10⁶ = USD 0.15` per 1M tokens. Output rate = `(4.2e-06 / 7) × 1,000,000 = 6.0e-07 × 10⁶ = USD 0.60` per 1M tokens.
- **Option B (Incorrect):** Off by a factor of `10`.
- **Option C (Incorrect):** Did not divide by `13` and `7` tokens respectively.
- **Option D (Incorrect):** Swaps input and output prices.

</details>

---

### 103. Question

Consider a chatbot using `"openai/gpt-4o-mini"` with a `system` message (`20` tokens), where every `user` prompt is `15` tokens and every `assistant` reply is `25` tokens.

Which statements about token counts across a 4-turn conversation are true? (Select every correct statement)

- [ ] **A.** Turn 1 sends `35` `prompt_tokens`.
- [ ] **B.** Each new turn increases `prompt_tokens` by `40` tokens (`25` assistant + `15` user).
- [ ] **C.** Turn 4 sends `155` `prompt_tokens`.
- [ ] **D.** Cumulative `prompt_tokens` billed across all 4 turns equals `155`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Turn 1 sends `system (20) + user (15) = 35` `prompt_tokens`.
- **Option B (Correct):** Appending the prior `assistant (25)` and new `user (15)` adds `40` `prompt_tokens` on each subsequent turn.
- **Option C (Correct):** `35 → 75 → 115 → 155` on Turn 4.
- **Option D (Incorrect):** `155` is Turn 4 alone; cumulative `prompt_tokens` across all 4 calls is `35 + 75 + 115 + 155 = 380`.

</details>

---

### 104. Question

In Cell 15 of `OpenRouter_LLM_Call.ipynb`, `call_with_retry(payload, max_retries=4)` uses `wait_seconds = 2 ** attempt` for `attempt in range(max_retries)`.

If all 4 attempts return HTTP `429`, how many total seconds does `time.sleep` wait, and which individual sleep intervals occur? (Select every correct statement)

- [ ] **A.** Total sleep time is `15` seconds (`1 + 2 + 4 + 8`).
- [ ] **B.** Attempt index `0` sleeps `1` second.
- [ ] **C.** Attempt index `3` sleeps `8` seconds before the loop exits and returns `None`.
- [ ] **D.** Total sleep time is `30` seconds (`2 + 4 + 8 + 16`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `range(4)` runs `attempt = 0, 1, 2, 3`, sleeping `2⁰ + 2¹ + 2² + 2³ = 1 + 2 + 4 + 8 = 15` seconds total.
- **Option B (Correct):** At `attempt = 0`, `2 ** 0 = 1s`.
- **Option C (Correct):** Because Cell 15 has no guard skipping sleep on the last iteration, `attempt = 3` sleeps `2 ** 3 = 8s` before printing `"Max retries exceeded."` and returning `None`.
- **Option D (Incorrect):** `2 + 4 + 8 + 16 = 30s` would require starting at `2¹`, not `2⁰`.

</details>

---

### 105. Question

Using the `"openai/gpt-4o-mini"` token pricing verified from Notebook Cells 4, 11, and 16 (`USD 0.15` per 1M input tokens and `USD 0.60` per 1M output tokens), a batch job runs `10,000` classification calls. Each call uses `200` `prompt_tokens` and `10` `completion_tokens`.

What is the total cost in USD for all 10,000 calls combined? (Enter a decimal number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.36`

#### Explanations:
1. Total input tokens = `10,000 × 200 = 2,000,000` (`2.0` million tokens).
2. Input cost = `2.0 × USD 0.15 = USD 0.30`.
3. Total output tokens = `10,000 × 10 = 100,000` (`0.1` million tokens).
4. Output cost = `0.1 × USD 0.60 = USD 0.06`.
5. Total cost = `0.30 + 0.06 = USD 0.36`.

</details>

---

### 106. Question

An evaluation script classifies `75` support tickets using `"meta-llama/llama-3.1-8b-instruct:free"`, which is capped at `20` requests per minute on OpenRouter. Assume each request itself takes negligible time and no `429` errors are allowed if the script paces requests per minute cleanly.

What is the minimum number of 1-minute windows (or whole minutes elapsed from start of batch 1 to start of final batch) needed to submit all 75 tickets? (Select every correct statement)

- [ ] **A.** It requires `4` minute-windows (`20 + 20 + 20 + 15 = 75`).
- [ ] **B.** With `20` requests fired immediately at `t = 0s`, `60s`, `120s`, and `180s`, all `75` requests complete their submission by `180` seconds (`3` minutes elapsed).
- [ ] **C.** Only `3` windows (`60` requests max) are sufficient for `75` requests.
- [ ] **D.** The final window submits `15` requests.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `ceil(75 / 20) = 4` rate-limit windows (`20 + 20 + 20 + 15 = 75`).
- **Option B (Correct):** Batch 1 at `t=0s`, Batch 2 at `t=60s`, Batch 3 at `t=120s`, Batch 4 at `t=180s` (`3` minutes after start).
- **Option C (Incorrect):** `3 × 20 = 60 < 75`.
- **Option D (Correct):** `75 - 3 × 20 = 15` requests remain in the 4th batch.

</details>

---

### 107. Question

Look at the `call_openrouter` retry loop from Pre-Read 1 with `max_retries=3` (`timeout=10`, `wait_time = 2 ** attempt`). Suppose Attempt 1 times out after `10s`, Wait—remember how `call_openrouter` handles `Timeout` vs `429`!

What is the exact elapsed time and return value if Attempt 1 raises `requests.exceptions.Timeout` after `10` seconds?

- [ ] **A.** `10` seconds elapsed; returns `(None, "Request timed out")` immediately with `0` retries.
- [ ] **B.** `17` seconds elapsed (`10 + 1 + 2 + 4`); retries `3` times.
- [ ] **C.** `30` seconds elapsed; retries `3` times with `10s` timeouts.
- [ ] **D.** `11` seconds elapsed; sleeps `1s` then aborts.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Pre-Read 1's `call_openrouter`, `except requests.exceptions.Timeout:` returns `(None, "Request timed out")` immediately without `continue` or `time.sleep`, so total time is just the single `10s` timeout.
- **Option B (Incorrect):** Only `HTTPError` with `status == 429` enters the sleep-and-retry path in Pre-Read 1's implementation.
- **Option C (Incorrect):** No retry occurs on `Timeout` in that exact function.
- **Option D (Incorrect):** `time.sleep` is not called in the `Timeout` branch.

</details>

---

### 108. Question

In Cell 16 of `OpenRouter_LLM_Call.ipynb`, `usage` reported `"prompt_tokens": 13`, `"completion_tokens": 15`, and `"total_tokens": 28` with `"max_tokens": 15`. If `prompt_tokens` stays `13` and you increase `max_tokens` to `120`, the model finishes naturally after `94` output tokens (`"finish_reason": "stop"`).

What is `total_tokens` in the new response? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `107`

#### Explanations:
1. `total_tokens = prompt_tokens + completion_tokens`.
2. Since the model stops naturally at `94` output tokens (which is below `max_tokens=120`), `completion_tokens = 94`.
3. `total_tokens = 13 + 94 = 107`.

</details>

---

### 109. Question

Compare three retry schedules when 3 consecutive `429` responses occur before a 4th attempt returns `200`:
- Schedule X (Pre-Read 2): `Retry-After` header is `2.0s` on every `429`, `max_retries=3`.
- Schedule Y (Notes): `wait_seconds = 2 * attempt` for `attempt in range(1, max_retries + 1)` with `max_retries=4`.
- Schedule Z (video_summary): `2^attempt` for `attempt = 1, 2, 3`.

Which statements about total sleep time before the 4th attempt succeeds are correct? (Select every correct statement)

- [ ] **A.** Schedule X sleeps `6.0` seconds total (`2.0 × 3`).
- [ ] **B.** Schedule Y sleeps `12` seconds total (`2 + 4 + 6`).
- [ ] **C.** Schedule Z sleeps `14` seconds total (`2 + 4 + 8`).
- [ ] **D.** Schedule X fails before reaching the 4th attempt.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Three `429` responses each sleep `2.0s`, totaling `6.0s`.
- **Option B (Correct):** At `attempt = 1, 2, 3`, `2 * attempt` sleeps `2 + 4 + 6 = 12s`; at `attempt = 4`, `200` returns immediately.
- **Option C (Correct):** `2¹ + 2² + 2³ = 2 + 4 + 8 = 14s`.
- **Option D (Incorrect):** Pre-Read 2 uses `range(max_retries + 1)` (`0, 1, 2, 3`), so `attempt = 3` IS the 4th attempt and succeeds!

</details>

---

### 110. Question

A developer runs Pre-Read 2's `call_with_retry(user_message, max_retries=3)` where `for attempt in range(max_retries + 1):` executes. Every single attempt receives HTTP `429` with `Retry-After: 3`.

How many total seconds does the function spend sleeping in `time.sleep()` before returning `("Gave up after max retries", 3)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12`

#### Explanations:
1. `range(max_retries + 1)` = `range(4)`, iterating over `attempt = 0, 1, 2, 3` (`4` total attempts).
2. In Pre-Read 2's code, every `429` branch executes `time.sleep(retry_after)` (`3` seconds) without skipping the final iteration.
3. Total sleep time = `4 × 3 = 12` seconds.

</details>

---

### 111. Question

A script sends a batch of `6` requests sequentially through a retry wrapper (`max_retries=3`, `2 ** attempt` backoff starting at `attempt=0`). Requests 1, 2, 3, and 6 succeed on their first attempt (`200`). Request 4 gets `429` once then `200`. Request 5 gets `429` twice then `200`.

Which counts accurately summarize this batch execution? (Select every correct statement)

- [ ] **A.** Total HTTP `POST` requests sent across the batch is `9` (`6` initial + `3` retries).
- [ ] **B.** Total `time.sleep()` calls executed is `3` (`1` for Request 4, `2` for Request 5).
- [ ] **C.** Total sleep duration across the batch is `4` seconds (`1s` + `1s + 2s`).
- [ ] **D.** Request 5 fails with `"Max retries exceeded"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Requests 1, 2, 3, 6 = `4` POSTs; Request 4 = `2` POSTs; Request 5 = `3` POSTs -> `4 + 2 + 3 = 9` POST requests.
- **Option B (Correct):** Request 4 sleeps once; Request 5 sleeps twice -> `3` sleeps total.
- **Option C (Correct):** Request 4 sleeps `2⁰ = 1s`; Request 5 sleeps `2⁰ + 2¹ = 1 + 2 = 3s`. Total = `1 + 3 = 4` seconds.
- **Option D (Incorrect):** Request 5 succeeds on its 3rd attempt (`attempt = 2`), which is within `range(3)`.

</details>

---

### 112. Question

A dataset contains `250` product reviews to be classified as `POSITIVE`, `NEGATIVE`, or `MIXED` using `ask_llm` from Cell 17. During the run, `240` reviews succeed on the first try (`200`), `8` hit `429` once and succeed on `ask_llm`'s single `2s` retry, and `2` hit `429` twice and return `None`.

How many total `requests.post` HTTP calls were made during the entire run? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `260`

#### Explanations:
1. `240` reviews × `1` POST call = `240` calls.
2. `8` reviews × `2` POST calls (initial + 1 retry) = `16` calls.
3. `2` reviews × `2` POST calls (initial + 1 retry before returning `None`) = `4` calls.
4. Total POST calls = `240 + 16 + 4 = 260`.

</details>

---

### 113. Question

Suppose a multi-turn assistant starts with `1` `system` message (`30` tokens). On every turn `t` (`t = 1, 2, 3`), the `user` sends `20` tokens and the `assistant` replies with `40` tokens. Suppose the model's context limit is `200` tokens (input + output combined on any single call).

Which statements are true when tracing Turns 1 through 3? (Select every correct statement)

- [ ] **A.** On Turn 1: input is `50` tokens, output is `40` tokens, total is `90` tokens (`≤ 200`).
- [ ] **B.** On Turn 2: input is `110` tokens (`50 + 40 + 20`), output is `40` tokens, total is `150` tokens (`≤ 200`).
- [ ] **C.** On Turn 3: input is `170` tokens (`110 + 40 + 20`), plus `40` output tokens = `210` tokens, exceeding the `200`-token window.
- [ ] **D.** Turn 3 has `5` messages in `messages` (`1` system + `3` user + `1` assistant).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Turn 1 = `30 + 20 = 50` input + `40` output = `90`.
- **Option B (Correct):** Turn 2 = `50 + 40 + 20 = 110` input + `40` output = `150`.
- **Option C (Correct):** Turn 3 = `110 + 40 + 20 = 170` input + `40` output = `210 > 200`, requiring truncation or summarization.
- **Option D (Incorrect):** Before sending Turn 3, `messages` has `1` system + `2` prior pairs (`4`) + `1` new user (`1`) = `6` messages (`2 × 3 = 6`), including `2` assistant replies, not `1`.

</details>

---

### 114. Question

An OpenRouter key has a spending limit of `USD 5.00`. A bug in a script repeatedly calls `"openai/gpt-4o-mini"` (`USD 0.15` per 1M input tokens, `USD 0.60` per 1M output tokens) with `1,000` input tokens and `500` output tokens per request.

What is the cost per request, and approximately how many requests will run before the `USD 5.00` key limit disables the key?

- [ ] **A.** `USD 0.00045` per request; ~`11,111` requests before hitting `USD 5.00`.
- [ ] **B.** `USD 0.0045` per request; ~`1,111` requests before hitting `USD 5.00`.
- [ ] **C.** `USD 0.00075` per request; ~`6,666` requests before hitting `USD 5.00`.
- [ ] **D.** `USD 0.45` per request; `11` requests before hitting `USD 5.00`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Input cost = `(1,000 / 1,000,000) × 0.15 = 0.00015`. Output cost = `(500 / 1,000,000) × 0.60 = 0.00030`. Total per request = `0.00045` USD. `5.00 / 0.00045 = 11,111.11` -> `11,111` requests.
- **Option B (Incorrect):** Off by a factor of `10` (`1,000 / 1,000,000` is `0.001`, not `0.01`).
- **Option C (Incorrect):** `0.00075` incorrectly adds `0.15 + 0.60` at `1,000` tokens each.
- **Option D (Incorrect):** Off by a factor of `1,000`.

</details>

---

### 115. Question

In Cell 4 of `OpenRouter_LLM_Call.ipynb`, `upstream_inference_prompt_cost` is `2.1e-06` for `14` prompt tokens and `upstream_inference_completions_cost` is `4.2e-06` for `7` completion tokens. Suppose a similar call has `40` prompt tokens and `25` completion tokens at the exact same per-token rates (`1.5e-07` input, `6.0e-07` output).

What is the total cost in USD, expressed in units of `10⁻⁶` USD (micro-dollars)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `21`

#### Explanations:
1. Input cost = `40 × 1.5e-07 = 6.0e-06` USD (`6` micro-dollars).
2. Output cost = `25 × 6.0e-07 = 15.0e-06` USD (`15` micro-dollars).
3. Total cost = `(6 + 15) × 10⁻⁶ = 21 × 10⁻⁶` USD (`21` micro-dollars).

</details>

---

### 116. Question

An engineering team runs an offline evaluation of a 20-case test suite (mirroring Cells 28–30 of `OpenRouter_LLM_Call.ipynb`).
- Zero-shot template gets `15/20` correct.
- Few-shot template with explicit edge-case rules gets `19/20` correct, but uses `3×` as many `prompt_tokens` per call (`180` vs `60` prompt tokens) and `5` output tokens per call (`USD 0.15`/1M input, `USD 0.60`/1M output).

Which statements accurately quantify the accuracy gain and cost difference per 20-case evaluation run? (Select every correct statement)

- [ ] **A.** Accuracy improves by `20` percentage points (from `75%` to `95%`).
- [ ] **B.** Zero-shot total input tokens across 20 cases = `1,200`; few-shot total input tokens = `3,600`.
- [ ] **C.** Few-shot costs `USD 0.0006` (`6.0e-04`) for the entire 20-case evaluation (`3,600 × 1.5e-07 + 100 × 6.0e-07`).
- [ ] **D.** Few-shot increases cost by `USD 3.60` per 20-case run.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `15/20 = 75%`, `19/20 = 95%` -> `+20` percentage points.
- **Option B (Correct):** `20 × 60 = 1,200`; `20 × 180 = 3,600`.
- **Option C (Correct):** `3,600 × 1.5e-07 = 5.4e-04`, plus `20 × 5 = 100` output tokens × `6.0e-07 = 0.6e-04` -> `6.0e-04 = USD 0.0006`.
- **Option D (Incorrect):** Total few-shot cost is `USD 0.0006`, nowhere near `USD 3.60`.

</details>

---

### 117. Question

In Cell 23 of `OpenRouter_LLM_Call.ipynb`, a store had `120` apples, sold `35%` in the morning, and sold `40` more in the afternoon. Suppose instead a store had `200` apples, sold `35%` in the morning, and sold `40` more in the afternoon.

How many apples are left? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `90`

#### Explanations:
1. Morning sales = `200 × 0.35 = 70` apples.
2. Remaining after morning = `200 - 70 = 130` apples.
3. Remaining after afternoon = `130 - 40 = 90` apples.

</details>

---

### 118. Question

Look at the HTTP status handling inside a custom wrapper combining Pre-Read 1 and `video_summary.md`:
- `200` -> parse and return immediately (`0` retries)
- `429` -> retry with `2 ** attempt` up to `max_retries=3` (`range(3)`)
- `400`, `401`, `403`, `404` -> abort immediately (`0` retries)

A batch of `10` requests encounters:
- `6` requests return `200` on first try
- `1` request returns `401` on first try
- `1` request returns `404` on first try
- `1` request returns `429`, then `200`
- `1` request returns `429`, `429`, `429` (exhausts retries)

Which totals accurately describe this batch? (Select every correct statement)

- [ ] **A.** Total HTTP `POST` calls executed = `13` (`6 + 1 + 1 + 2 + 3`).
- [ ] **B.** Total `200` successes achieved = `7` (`6` immediate + `1` recovered).
- [ ] **C.** Total aborted non-retryable client errors (`401`/`404`) = `2`.
- [ ] **D.** Total sleep time across the batch = `15` seconds.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `6×1 + 1×1 + 1×1 + 1×2 + 1×3 = 13` POST calls.
- **Option B (Correct):** `6 + 1 = 7` requests eventually returned `200`.
- **Option C (Correct):** Both `401` and `404` aborted immediately (`2` total).
- **Option D (Incorrect):** The single-retry `429` slept `1s` (`2⁰`), and the 3-failure `429` slept `1 + 2 + 4 = 7s`, totaling `1 + 7 = 8s` (or `4s` if skipping last sleep), not `15s`.

</details>

---

### 119. Question

Suppose a Python script calls `call_openrouter(payload, api_key, max_retries=4)` where `timeout=10` and `wait_time = 2 ** attempt` for `attempt in range(max_retries)`. Each `429` server response takes `0.5` seconds of network round-trip latency before returning `429`, and the final `200` response takes `1.0` second.

If Attempt 1 (`attempt=0`), Attempt 2 (`attempt=1`), and Attempt 3 (`attempt=2`) all return `429`, and Attempt 4 (`attempt=3`) returns `200`, what is the total wall-clock elapsed time in seconds from start to finish? (Enter a decimal number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9.5`

#### Explanations:
1. Network latency: three `429` responses × `0.5s` = `1.5s`, plus one `200` response × `1.0s` = `1.0s` -> `2.5s` total HTTP time.
2. Backoff sleep time: `attempt=0` sleeps `2⁰ = 1.0s`, `attempt=1` sleeps `2¹ = 2.0s`, `attempt=2` sleeps `2² = 4.0s` -> `1.0 + 2.0 + 4.0 = 7.0s`.
3. Total elapsed time = `2.5 + 7.0 = 9.5` seconds.

</details>

---

### 120. Question

Consider a chatbot storing conversation history in `messages`, starting with a `system` message (`1` dict). After `N` complete user-assistant turns, the developer trims the oldest `user`+`assistant` pairs while keeping the `system` message so `len(messages)` never exceeds `11` dictionaries right before sending the next `user` message.

What is the maximum number of complete prior turns (`user` + `assistant` pairs) that can remain alongside the `system` message and the new `user` prompt when `len(messages) == 11`?

- [ ] **A.** `4` complete prior pairs (`1` system + `4×2` prior messages + `1` new user = `10`... wait: `1 + 4×2 + 1 = 10` < `11`; `5` complete prior pairs would give `1 + 10 + 1 = 12`). Actually `len(messages)` right before sending a new user turn is always even (`2k`), so `len(messages) <= 11` allows at most `10` messages (`4` prior pairs + `1` system + `1` new user).
- [ ] **B.** `5` complete prior pairs (`1` system + `10` messages = `11` total, leaving no room for the new `user` message).
- [ ] **C.** `10` complete prior pairs.
- [ ] **D.** `9` complete prior pairs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Right before sending a `user` turn, `messages` contains `1` `system` + `2P` prior turns + `1` new `user` = `2P + 2` items (always even). Requiring `2P + 2 ≤ 11` gives `2P ≤ 9`, so `P = 4` complete prior pairs (`1 + 8 + 1 = 10 ≤ 11`).
- **Option B (Incorrect):** `5` prior pairs + `1` system + `1` new user = `12 > 11`.
- **Option C (Incorrect):** `10` pairs would require `22` messages.
- **Option D (Incorrect):** `9` pairs would require `20` messages.

</details>

---

### 121. Question

A script reads a JSON response from OpenRouter:
`data = {"choices": [{"message": {"role": "assistant", "content": "Paris"}, "finish_reason": "stop"}], "usage": {"prompt_tokens": 18, "completion_tokens": 2, "total_tokens": 20}}`
Suppose `parse_response_safely(data)` returns `(content, err)`, and you execute `len(content) + data["usage"]["total_tokens"]`.

What integer value does that expression evaluate to? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `25`

#### Explanations:
1. `parse_response_safely(data)` returns `("Paris", None)`, so `content = "Paris"`.
2. `len("Paris") = 5`.
3. `data["usage"]["total_tokens"] = 20`.
4. `5 + 20 = 25`.

</details>

---

### 122. Question

A developer inspects the actual JSON output from Cell 4 (`"prompt_tokens": 14`, `"completion_tokens": 7`, `"cost": 6.3e-06`) and Cell 16 (`"prompt_tokens": 13`, `"completion_tokens": 15`, `"cost": 1.095e-05`) of `OpenRouter_LLM_Call.ipynb`.

Which statements accurately compare the two calls? (Select every correct statement)

- [ ] **A.** Cell 16 used `1` fewer `prompt_token` (`13` vs `14`) yet cost `73.8%` more overall (`1.095e-05` vs `6.3e-06`) because output tokens cost `4×` as much per token (`6.0e-07` vs `1.5e-07`) and Cell 16 generated `15` completion tokens instead of `7`.
- [ ] **B.** Cell 4 finished naturally (`"finish_reason": "stop"`), whereas Cell 16 was truncated at `max_tokens=15` (`"finish_reason": "length"`).
- [ ] **C.** Cell 4 was served by `provider: "Azure"` while Cell 16 was served by `provider: "OpenAI"`, both under the same `"model": "openai/gpt-4o-mini"` slug.
- [ ] **D.** Cell 16 cost less than Cell 4 because `prompt_tokens` decreased.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(1.095e-05 - 6.3e-06) / 6.3e-06 = 4.65e-06 / 6.3e-06 ≈ 0.7381` (`+73.8%`), driven by `completion_tokens` jumping from `7` to `15` at `4×` the per-token rate of input tokens.
- **Option B (Correct):** Cell 4 shows `'finish_reason': 'stop'`; Cell 16 shows `'finish_reason': 'length'`.
- **Option C (Correct):** Cell 4 output shows `'provider': 'Azure'`, while Cell 16 shows `'provider': 'OpenAI'`.
- **Option D (Incorrect):** `1.095e-05 > 6.3e-06`.

</details>

---

### 123. Question

In Cell 27 of `OpenRouter_LLM_Call.ipynb`, a train travels `60 km` in the first hour and increases its speed by `20 km/h` for the next `2` hours (`220 km` total). Suppose instead the train travels `55 km` in the first hour and then increases its speed by `25 km/h` for the next `3` hours.

What is the total distance traveled in kilometers? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `295`

#### Explanations:
1. Hour 1 distance = `55` km (speed = `55` km/h).
2. New speed for the next 3 hours = `55 + 25 = 80` km/h.
3. Distance in next 3 hours = `80 × 3 = 240` km.
4. Total distance = `55 + 240 = 295` km.

</details>

---

### 124. Question

A developer combines all best practices from the 5 course materials into a single OpenRouter client script:
1. Load `OPENROUTER_API_KEY` via `load_dotenv()` / Colab Secrets (never hardcoded).
2. Use `"openrouter/free"` (or a `provider/model` slug with a USD key cap + expiration).
3. Maintain client-side `messages` history (`system`, `user`, `assistant`).
4. Check `response.status_code` (`200`, `400`, `401`, `402`, `403`, `404`, `429`), use `.get()` defensively, inspect `finish_reason`, and retry `429` with `Retry-After` or capped exponential backoff + `timeout`.

Which outcomes does this combined architecture prevent? (Select every correct statement)

- [ ] **A.** Secret leakage in Git commits and unhandled `KeyError` crashes on `401`/`429` JSON error payloads.
- [ ] **B.** Infinite hangs on stalled HTTP connections or unending `429` loops, and silent mid-sentence truncation going undetected.
- [ ] **C.** Sudden script breakage when individual `:free` community model slugs rotate out (when using `"openrouter/free"`).
- [ ] **D.** The need for any HTTP `POST` request or internet connection when querying OpenRouter models.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.env`/Secrets + `.gitignore` prevents repo leaks, and status-code checks + `.get()` prevent `KeyError` on error JSON.
- **Option B (Correct):** `timeout`, capped `max_retries`, and checking `finish_reason == "length"` address network hangs, infinite retry loops, and silent truncation.
- **Option C (Correct):** `"openrouter/free"` auto-routes across currently active free models.
- **Option D (Incorrect):** Calling OpenRouter always requires HTTP `POST` over an active network connection.

</details>

---

### 125. Question

A script runs `call_with_retry` from Pre-Read 1 (`for attempt in range(max_retries):`, `wait_time = 2 ** attempt`) with `max_retries=5`. Every attempt returns HTTP `429` before the loop terminates with `Max retries (5) exceeded`.

How many total seconds did `time.sleep` wait across all iterations combined? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `31`

#### Explanations:
1. `range(5)` iterates over `attempt = 0, 1, 2, 3, 4`.
2. Each `429` waits `2 ** attempt` seconds: `2⁰ + 2¹ + 2² + 2³ + 2⁴ = 1 + 2 + 4 + 8 + 16`.
3. Total wait time = `31` seconds.

</details>
