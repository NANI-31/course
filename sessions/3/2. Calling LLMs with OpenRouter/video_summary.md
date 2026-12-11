# Large Language Models and API Integration Using OpenRouter

> **Lecture Summary**: Practical guide on how Large Language Models (LLMs) perform token prediction and how to programmatically interface with proprietary and open-weight models using Python and OpenRouter as a unified gateway API.

---

## 1. How LLMs Predict the Next Token

Before integrating models into code, it is essential to understand the computational pipeline behind text generation:

1. **Tokenization Process:** Input text (e.g., `"What is the capital of India?"`) is split into tokens and converted into numerical IDs by the tokenizer.
2. **Embeddings:** Each token ID is mapped to a high-dimensional dense vector representing semantic meaning.
3. **Positional Embeddings:** Sequence order encodings are added to embeddings to preserve syntax and structure.
4. **Transformer Processing:** Embeddings pass through multi-head self-attention and feed-forward layers to capture contextual dependencies.
5. **Output Generation:** The model outputs continuous vectors corresponding to the vocabulary size.
6. **Probability Calculation:** A dot product projection followed by the **Softmax** function yields probability scores for every token in the vocabulary.
7. **Temperature Control:** The `temperature` parameter (`0.0` – `2.0`) adjusts sampling distribution sharpness:
   - **Low values (close to 0):** Deterministic, reproducible, focused output.
   - **Neutral values (~0.7):** Balanced creativity and structural coherence.
   - **High values (1.5 – 2.0):** Highly diverse, exploratory, creative output.

---

## 2. Why Access LLMs Through Code?

While web interfaces (like ChatGPT or Claude.ai) are convenient for human chat, programmatic access is necessary for engineering workflows:

- **Automation:** Eliminates manual human intervention by integrating models directly into automated software pipelines.
- **Agent Building:** Enables autonomous agents (e.g., customer support, flight booking, code review) to query LLMs and combine reasoning with external APIs, databases, and tools.
- **Custom Integration:** Allows embedding model intelligence into bespoke web applications, mobile apps, and enterprise backends.

---

## 3. Methods to Access Large Language Models

| Access Method | Description | Consideration |
| :--- | :--- | :--- |
| **OpenAI SDK** | Official client library provided directly by OpenAI. | Requires separate credentials, SDK installations, and syntax for each individual provider. |
| **Hugging Face** | Centralized hub for open-weight and open-source models. | Primarily suited for hosting, fine-tuning, or open-source inference pipelines. |
| **LangChain** | Framework specialized in building chains, agents, and complex RAG workflows. | Abstraction layer on top of direct API calls. |
| **Groq** | Ultra-fast inference engine for select open-source models (e.g., Llama). | Highly specialized for low-latency inference. |
| **OpenRouter** | Unified aggregator gateway providing single-endpoint access to all major providers. | Single API key accesses OpenAI, Anthropic Claude, Google Gemini, Meta Llama, etc. |

---

## 4. OpenRouter as a Unified Gateway

- **Single Access Point:** Acts as a universal proxy, removing the need to manage disparate SDKs and vendor-specific authentication protocols.
- **Multi-Provider Portfolio:** Switch seamlessly between models from OpenAI, Anthropic, Meta, Google, Mistral, and Cohere by changing a single string parameter.
- **Simplified Billing & Architecture:** Centralizes billing, provides unified spending caps, and standardizes payload schemas across all models.

---

## 5. API Key Security and Authentication

### Registration & Key Setup
1. **Sign Up:** Register at [openrouter.ai](https://openrouter.ai) and verify your email.
2. **Billing Controls:** Add payment credits and configure spending limits to prevent unintended usage overruns.
3. **Key Generation:** Create API keys with custom expirations (e.g., 1 hour, 1 day, or persistent).

### Security Best Practices
- **Never Hardcode Keys:** API keys are sensitive secrets that grant direct access to billed resources. Never paste raw keys in public code.
- **Environment Variables:** Store keys in `.env` files and load them dynamically via `os.environ` or `python-dotenv`.
- **Version Control Exclusions:** Always include `.env` in `.gitignore` to prevent leaking secrets to GitHub.
- **Cloud Notebooks (Google Colab):** Use Colab's native Secrets Manager (`UserData`) rather than plaintext cell variables.

---

## 6. HTTP Communication & API Request Structure

Communication with model endpoints occurs over **HTTP** using standard **POST** requests:

- **Endpoint URL:** `https://openrouter.ai/api/v1/chat/completions`
- **Method:** `POST`
- **Headers:** Specify authentication bearer token and data MIME type.
- **Payload:** JSON-encoded parameters declaring the target model, message history, and decoding options.
- **Response Format:** JSON object containing generation choices, token usage, and status metadata.

---

## 7. Request Structure and Headers

### Request Headers
```http
Authorization: Bearer YOUR_OPENROUTER_API_KEY
Content-Type: application/json
```
- **Authorization:** Authenticates the caller, links requests to your billing account, and authorizes resource consumption.
- **Content-Type:** Declares JSON format for the request payload.

### Request Payload Parameters
- `model`: Specifies the identifier of the desired model (e.g., `"openai/gpt-4o-mini"`).
- `messages`: An ordered array of message objects representing the conversation state.
- `temperature`: Float value (`0.0` – `2.0`) tuning output randomness.
- `max_tokens`: Hard ceiling limiting the maximum number of completion tokens generated.

---

## 8. Message Structure and Roles

Conversation histories consist of structured message dictionaries with defined roles:

### Role Types
1. **System Message (`system`):** Establishes the foundational persona, behavioral boundaries, and tone of the assistant.
   - *Example:* `"You are a concise financial analyst."` vs. `"You are a supportive coding mentor."`
   - *Impact:* Fundamentally shifts vocabulary, depth, and output formatting. Highly recommended for predictable system behavior.
2. **User Message (`user`):** The prompt, query, or instruction submitted by the end user.
3. **Assistant Message (`assistant`):** Prior responses generated by the model, used to maintain multi-turn conversational context.

### JSON Message Schema
```json
{
  "role": "system",
  "content": "You are a helpful assistant"
}
```

---

## 9. Practical Implementation in Python

Below is a complete, minimal implementation of an API request using Python's standard `requests` and `json` libraries:

```python
import os
import json
import requests

API_KEY = os.environ.get("OPENROUTER_API_KEY")
URL = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "model": "openai/gpt-4o-mini",
    "messages": [
        {"role": "system", "content": "You are a concise technical assistant."},
        {"role": "user", "content": "What is the difference between classification and regression?"}
    ],
    "temperature": 0.7,
    "max_tokens": 150
}

response = requests.post(URL, headers=headers, json=payload)
response_data = response.json()
```

---

## 10. JSON Parsing and Response Extraction

API responses return deeply nested JSON structures:

```python
# Parse the JSON response body
response_data = response.json()

# Extract the generated text message
message_content = response_data["choices"][0]["message"]["content"]
finish_reason = response_data["choices"][0]["finish_reason"]

print("Generated Response:
", message_content)
```

### Engineering Best Practices
- **Helper Functions:** Wrap raw network calls and dictionary lookups in clean, reusable functions.
- **Type Hints & Docstrings:** Explicitly document argument types, return types, and exceptions to ensure production code quality.

---

## 11. Understanding Finish Reasons

The `finish_reason` metadata attribute explains why generation ceased:

| Finish Reason | Meaning | Handling Strategy |
| :--- | :--- | :--- |
| `"stop"` | Model reached natural completion or hit an explicit stop sequence. | Response is complete and ready for downstream use. |
| `"length"` | Generation was abruptly cut off by the `max_tokens` limit. | Response is truncated; consider increasing `max_tokens` or implementing continuation logic. |

---

## 12. Error Handling & HTTP Status Codes

Robust production pipelines must inspect HTTP status codes before attempting to parse response bodies:

| Status Code | Meaning | Cause & Remediation |
| :--- | :--- | :--- |
| **200** | Success | Request succeeded; payload parsed normally. |
| **400** | Bad Request | Malformed JSON, invalid parameters, or unsupported model arguments. |
| **401** | Unauthorized | Missing or invalid API key in `Authorization` header. |
| **403** | Forbidden | Insufficient credits or permissions for the requested model. |
| **404** | Not Found | Incorrect API endpoint URL or decommissioned model name. |
| **429** | Rate Limited | Request quota exceeded; back off and retry. |

### Retry Logic with Exponential Backoff
Temporary network hiccups and `429 Rate Limit` errors should be handled with exponential backoff:
1. Attempt the request.
2. If transient failure occurs, wait `2^attempt` seconds (e.g., 2s, 4s, 8s).
3. Retry up to a configured threshold (e.g., 3 attempts).
4. Raise an exception if all retries are exhausted.

---

## 13. LLM Limitations and Characteristics

- **Stateless Nature:** LLMs remember nothing from previous calls. Each HTTP request is completely isolated.
- **No Inherent Memory:** Conversational memory must be maintained on the client side and re-transmitted in the `messages` list.
- **Hallucination Risk:** Models generate probabilistic completions; they can state incorrect facts with high grammatical confidence.
- **Finite Context Window:** Long conversation histories must eventually be truncated or summarized to stay within token limits.

---

## 14. Free vs. Paid Models and Model Selection

- **Free Tier Models:** OpenRouter hosts select free-to-use community models (e.g., smaller Llama variants marked with `:free`).
- **Proprietary Models:** Frontier models from OpenAI, Anthropic, and Google consume credits per million tokens.
- **Universal Format:** Models use the `provider/model-name` nomenclature:
  - `"openai/gpt-4o-mini"`
  - `"anthropic/claude-3.5-sonnet"`
  - `"meta-llama/llama-3.1-8b-instruct:free"`
- **Spending Caps:** Always set account-level hard limits on OpenRouter to protect against runaway loops in code.

---

## 15. Multi-Turn Conversation Flow

To build interactive assistants, maintain a running list of conversation turns and append each exchange:

```python
conversation_history = [
    {"role": "system", "content": "You are a helpful programming tutor."}
]

def chat(user_query):
    conversation_history.append({"role": "user", "content": user_query})
    
    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": conversation_history
    }
    
    res = requests.post(URL, headers=headers, json=payload).json()
    reply = res["choices"][0]["message"]["content"]
    
    # Append assistant reply to preserve context for the next turn
    conversation_history.append({"role": "assistant", "content": reply})
    return reply
```

---

## 16. Key Takeaways

1. LLMs are accessed in software via standard HTTP POST calls returning JSON payloads.
2. OpenRouter provides a single unified interface and API key to access hundreds of models across all top providers.
3. System messages provide critical persona conditioning and behavioral guidance.
4. Always implement exponential backoff retry loops and inspect `finish_reason` in production systems.
5. Conversational state is client-managed and must be explicitly serialized across API invocations.
