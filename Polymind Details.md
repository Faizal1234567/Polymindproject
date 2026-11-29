**Slide 1:** Introduction



Project Title:

Polymind: A Bloom’s Taxonomy-Guided Multi-LLM Query Routing Framework



Presented by:

Shaik Mahammad Faizal Ur Sameer

M.Sc. Computer Science

Artificial Intelligence and Machine Learning

Rajiv Gandhi National Institute of Youth Development



Date:

19/11/2025



**Slide 2**: Problem Statement: "No single large language model (LLM) consistently performs well across all domains, such as coding, mathematics, reasoning, and research. This forces users to manually choose a model for each query, which is inefficient, inconsistent, and often inaccurate. The challenge is to intelligently analyse user queries and automatically route them to the most suitable LLM(s) to ensure accurate, efficient, and reliable responses."



Solution: Unified multi-model system that automatically routes queries.



**Slide 3**:Polymind addresses this problem by:

* ###### Using Bloom’s Taxonomy to assess cognitive complexity(Add an image of the bloom\_level Taxonomy),
* ###### Performing semantic and domain analysis of queries,
* ###### Routing them through OpenRouter to a curated set of specialised models,
* ###### And combining their outputs through a Min-Max ensemble ranking and summarisation for more accurate final answers.



**Slide 4:** System Overview

* Polymind connects to multiple large language models (LLMs) through the OpenRouter API, which includes models like DeepSeek, Qwen3-Coder, Tongyi DeepResearch, Nemotron, MiniMax, and Gemma.
* It first analyzes the meaning (semantics), tone (sentiment), and topic (domain) of the user’s question.
* It then classifies the question’s difficulty level using Bloom’s Taxonomy (from basic to creative thinking).
* Based on this analysis, Polymind decides to send the query to a single best-fit model or a group of models.
* All selected models generate answers. These are scored using a Min-Max strategy to keep the best ones.
* A summarizer model merges the top answers into a clear, complete response.
* The final result is shown to the user through a simple Streamlit interface.

\[Figure Placeholder: Polymind System Architecture Diagram]



**Slide 5**: Key Contributions

* Combines semantic analysis with Bloom’s taxonomy for smart model selection
* Supports both single-model and multi-model routing depending on task complexity
* Uses Min-Max ensemble scoring to filter and rank model responses
* The summarisation layer ensures coherent and high-quality final answers
* Provides: Deployable

            A modular framework with

            security

            scalability features



**Slide 6**: Core Components

* Query Analyzer: Extracts intent, sentiment, and semantic features from the query
* Bloom Classifier: Assigns a cognitive complexity level using NLP classifiers
* Domain Detector: Determines task domain (code, math, writing, etc.)
* Routing Engine: Selects optimal model(s) based on analysis results
* Ensemble Evaluator: Scores and filters responses using the Min-Max strategy
* Summarizer: Consolidates top outputs into a final, unified answer



**Slide 7**: Step-by-Step Workflow:

1\. User Query Input

2\. Preprocessing Layer (Normalization + Cleaning)

3\. Parallel Analysis \& Classification

* Semantic \& Sentiment Analysis
* Bloom’s Taxonomy Classification
* Domain Detection

4\. Routing Engine (Single / Dual / Ensemble)

5\. Model Execution Path

* Single Model Output
* Multi-Model Ensemble

6\. Min-Max Ensemble (Scoring + Summarization)

7\. Final Response (Returned to Streamlit)



\[Figure Placeholder: Functional Workflow Diagram]



**Slide 8**: Bloom \& Domain Logic

1. Bloom’s Levels Guide Complexity:

* Level 1–2: Use one lightweight model
* Level 3–4: Use two specialized models
* Level 5–6: Use 3–6 models for ensemble output



2\. Domain Analysis Informs Routing:

* Coding → Qwen3-Coder, DeepSeek
* Math → DeepSeek, Nemotron
* Research → Tongyi, Gemma
* General → Gemma, MiniMax



**Slide 9**: Implementation Stack

* Frontend: Streamlit UI for user interaction
* Security: bcrypt for password hashing
* Database: SQL for credential and chat storage
* Backend: Python for logic, classification, and model calls
* API Access: OpenRouter to reach multiple LLMs
* Deployment: Docker containers for consistent environments



**Slide 10**: Model Routing and Ensemble :

* Model selection based on Bloom level and domain match
* Calls one or more LLMs using the OpenRouter API
* Evaluator LLM assigns scores to each model’s output
* Filters low-scoring responses (Min Step)
* Selects top-scoring responses (Max Step)
* Summarizer LLM merges and refines the final response



\[Figure Placeholder: Model Routing \& Scoring Diagram]



**Slide 11**: Deployment Architecture



1. Dockerized backend containing:

* Streamlit interface
* Query analysis logic
* Routing controller
* SQL database

2\. ngrok exposes the container to the public internet

3\. Ensures portability and ease of local-to-global access

\[Figure Placeholder: Deployment Diagram]



**Slide 12**: Summary \& Future Work



* Multi-model routing improves accuracy and reduces hallucination
* Ensemble + summarizer ensures consistent, coherent responses



Future Plans:

* Add multimodal support (image/audio inputs)
* Build an automated benchmarking system
* Use reinforcement learning for smarter routing
* Cloud deployment with load balancing



**Slide 13**: Thank You



Questions?

Contact: \[s.faizalsameer@gmail.com]

