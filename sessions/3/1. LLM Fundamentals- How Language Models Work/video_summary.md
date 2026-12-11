# Generative AI and Large Language Models: Overview and Core Concepts

> **Lecture Summary**: Comprehensive introduction to Generative AI with a focus on how Large Language Models (LLMs) work, covering fundamental mechanisms, terminology, and practical parameters used to control model outputs.

---

## 1. Overview of Large Language Models

### What are Large Language Models?

- **Paradigm Shift:** Large Language Models (LLMs) represent a fundamental paradigm shift from traditional machine learning models.
- **General-Purpose Architecture:** Unlike classical ML models trained for a single specific task (such as binary classification or numeric regression), LLMs are pre-trained on massive, diverse datasets and can perform multiple downstream tasks without task-specific retraining.
- **Versatility:** These generic foundation models handle translation, summarization, question answering, code generation, and reasoning out of the box.
- **Prominent Examples:**
  - **OpenAI:** GPT series (GPT-3.5, GPT-4, GPT-4o)
  - **Anthropic:** Claude series (Claude 3.5 Sonnet, Claude 3 Opus)
  - **Google:** Gemini series (Gemini 1.5 Flash, Gemini 1.5 Pro)
  - **Meta:** Llama series (Llama 2, Llama 3, Llama 3.1)

### Why "Large" Language Models?

- **Parameter Scale:** The term _"large"_ refers to the enormous number of learnable parameters (weights and biases) contained within the model's neural architecture.
- **Classical ML vs. Modern LLMs:**
  - _Multiple Linear Regression:_ `Y = β₀ + β₁X₁ + β₂X₂` has only **3 parameters**.
  - _Modern LLMs:_ Scale from billions to trillions of parameters:
    - **Llama 7B:** 7 billion parameters
    - **Frontier Proprietary Models:** 1.5+ trillion parameters
- **Role of Parameters:** These billions of parameters encode syntactic grammar, factual knowledge, and reasoning heuristics learned during internet-scale pre-training.

---

## 2. Types of Language Models

### Proprietary (Frontier) Models

Commercial closed-source models accessible strictly via vendor APIs or hosted web interfaces:

- **OpenAI:** GPT series (GPT-3.5, GPT-4, GPT-4o, etc.)
- **Anthropic:** Claude series (Claude 3.5 Sonnet, Claude 3 Haiku, etc.)
- **Google:** Gemini series (Gemini 1.5 Flash, Gemini 1.5 Pro, etc.)

### Open-Weight Models

Models whose pre-trained weights are publicly available for local execution, self-hosting, and fine-tuning:

- **Meta:** Llama series (Llama 7B, 13B, 70B, 405B)
- **DeepSeek:** DeepSeek-V2, DeepSeek-Coder, DeepSeek-R1
- **Mistral AI & Others:** Open-source foundation models

---

## 3. Core Mechanism: How LLMs Generate Text

### Understanding "Generative" Models

- **Pattern Synthesis:** Generative models create net-new content based on probabilistic patterns learned during training, rather than retrieving static text snippets from a database.
- **Inputs & Outputs:**
  - _Input:_ Natural language text prompts.
  - _Output:_ Newly synthesized text (multimodal models can also generate images, audio, and video).
- **Practical Example:** Writing a formal business email from a one-sentence instruction. The model constructs the syntax and semantics dynamically.

### The Next Token Prediction Process

At its core, an LLM performs one foundational task repeatedly: **predicting the next token given an input context**.

```
Input Prompt ──► [Tokenization] ──► [Embeddings + Positional Encoding] ──► [Self-Attention / Transformer] ──► [Softmax Probabilities] ──► Next Token
```

#### Step 1: Tokenization

- Text is converted into discrete numerical IDs called **tokens**.
- Tokens are not strictly words; larger or uncommon words are split into subword fragments:
  - _Example:_ `"accountability"` → `"account"` + `"ability"`.
- Each model family employs its own custom tokenizer with fixed vocabulary size (typically ~50,000 to 100,000 tokens for English and multilingual support).

#### Step 2: Token-to-Embedding Conversion

- Each token ID is looked up in an embedding matrix to retrieve a high-dimensional vector representation.
- Vector representations typically range from 50 to 300 dimensions in educational models, and 4,096+ dimensions in production frontier LLMs.
- Embeddings capture semantic geometry and conceptual analogies:
  - _Vector Arithmetic:_ `King - Man + Woman ≈ Queen`.

#### Step 3: Positional Encoding

- Because natural language meaning is inherently sequence-dependent, positional encodings are added directly to token embeddings.
- This ensures the model distinguishes `"Dog bites man"` from `"Man bites dog"`.

#### Step 4: Self-Attention Mechanism

- Introduced in the seminal 2017 paper _"Attention is All You Need"_.
- Analyzes pairwise relationships between all tokens across the input sequence simultaneously.
- Dynamically computes attention weights to construct rich, context-aware token representations.

#### Step 5: Next Token Prediction & Softmax

- The context-aware representation is projected across the entire vocabulary via a dot product.
- Raw projection scores (logits) are converted into a normalized probability distribution using the **Softmax** function.
- The model selects the next token based on probability ranking and decoding parameters.
  - _Example Query:_ `"What is the capital of India?"`
  - Self-attention highlights the semantic link between `"capital"` and `"India"`.
  - The token `"New Delhi"` receives the highest probability (> 0.90) and is output next.

---

## 4. Knowledge Representation in LLMs

| Characteristic            | Architectural Reality                                                                                                                 |
| :------------------------ | :------------------------------------------------------------------------------------------------------------------------------------ |
| **No External Database**  | LLMs do not query an external search engine or database during inference unless explicitly augmented (e.g., via RAG or Tool Calling). |
| **Parametric Memory**     | All knowledge is stored as static numerical weights (parameters) adjusted during pre-training.                                        |
| **Knowledge Cutoff Date** | Each model has a strict training cutoff date; events occurring after this date cannot be recalled by the base model.                  |
| **Pre-Trained Nature**    | Updating base knowledge requires fine-tuning, continuous pre-training, or dynamic runtime context injection (RAG).                    |

---

## 5. Controlling LLM Output

Developers adjust decoding hyperparameters to control determinism, creativity, and token length.

### 1. Temperature Parameter

Controls the sharpness of the softmax probability distribution:

- **Range:** `0.0` to `2.0`
- **Temperature = 0:** Highly deterministic (greedy search). The model always selects the highest-probability token. Best for coding, math, and factual Q&A.
- **Temperature = 1:** Balanced output reflecting natural training distribution probabilities.
- **Temperature > 1:** High variance and creativity. Flattens the probability curve, increasing the chance of less obvious token choices.

### 2. Top-P (Nucleus) Sampling

An alternative or complement to temperature that limits token consideration to a dynamic top probability mass:

- **How It Works:** Sets a cumulative probability threshold `P`. The model pools only the top tokens whose combined probabilities reach `P`.
- **Example:** If `P = 0.6` and the top tokens have probabilities `[0.40, 0.35, 0.15, 0.05, ...]`, the model samples strictly from the first two tokens (`0.40 + 0.35 = 0.75 >= 0.60`).
- **Benefit:** Filters out the long tail of implausible tokens while preserving natural variation.

### 3. Context Window

The maximum number of tokens an LLM can ingest and generate in a single request lifecycle:

| Model Tier               | Context Window Size         | Typical Application                                |
| :----------------------- | :-------------------------- | :------------------------------------------------- |
| **Small Models**         | 4,000 – 8,000 tokens        | Single-turn tasks, classification, short summaries |
| **Medium Models**        | 25,000 – 128,000 tokens     | Multi-turn chat conversations, document Q&A        |
| **Large-Context Models** | 128,000 – 1,000,000+ tokens | Full codebases, books, lengthy financial reports   |

- **Operational Impact:**
  - Directly bounds how much historical conversation or external documentation can be sent in a prompt.
  - Dictates API pricing (standard models bill per million input and output tokens).

---

## 6. Training Large Language Models

- **Self-Supervised Objective:** Models learn by predicting masked or subsequent tokens across billions of web pages, books, code repositories, and articles.
- **Scale:** Billions of training examples of `[input sequence → next token]` tune billions of weights using backpropagation and gradient descent.
- **Key Insight:** Complex cognitive capabilities (translation, summarization, coding, and multi-step reasoning) emerge naturally from large-scale next-token prediction over diverse data.

---

## 7. Important Considerations & Best Practices

- **Knowledge Cutoff Constraints:** The base model cannot recall recent real-time information; bridge this gap using RAG (Retrieval-Augmented Generation) or external search tools.
- **Stateless Inference:** LLMs possess no persistent memory of previous user requests; all conversational history must be supplied explicitly in the request payload.
- **Parameter Tuning Rule of Thumb:**
  - _Factual / Code / Extraction Tasks:_ Use low temperature (`0.0` – `0.2`) and low Top-P.
  - _Brainstorming / Creative Writing:_ Use moderate-to-high temperature (`0.7` – `1.2`).

---

## 8. Recommended Resources & Mathematical Foundations

### Recommended Reading

- **Book:** _"AI Engineering"_ by Chip Huyen
- **Foundational Paper:** _"Attention is All You Need"_ (Vaswani et al., 2017) — The landmark paper introducing Transformers and multi-head self-attention.

### Mathematical Prerequisites

- **Linear Algebra:** Vector spaces, matrix transformations, dot products, cosine similarity.
- **Calculus & Optimization:** Gradient descent, partial derivatives, loss functions.
- **Probability & Statistics:** Softmax distributions, sampling techniques, cross-entropy loss.
