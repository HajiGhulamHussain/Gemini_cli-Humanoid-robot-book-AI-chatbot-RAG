---
id: 0050
title: Provided Verification & Testing Support for RAG Chatbot
stage: verification
date: 2025-12-23
surface: agent
model: gemini
feature: rag-chatbot-testing
branch: unknown
user: null
command: "Next task: Verification & Testing support.Please:1. Provide step-by-step instructions to test the /api/v1/chat endpoint locally.2. Give 3 example curl or Postman requests (English + Roman Urdu).3. Explain expected correct vs incorrect responses.4. Explain common runtime errors and fixes (OpenAI key, Qdrant, import issues).Do not write new features.hi"
labels: ["testing", "verification", "fastapi", "chatbot", "debugging", "documentation"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
tests:

---

## Prompt

Next task: Verification & Testing support.Please:1. Provide step-by-step instructions to test the /api/v1/chat endpoint locally.2. Give 3 example curl or Postman requests (English + Roman Urdu).3. Explain expected correct vs incorrect responses.4. Explain common runtime errors and fixes (OpenAI key, Qdrant, import issues).Do not write new features.hi

## Response snapshot

Here's a summary of what I've done:

**Phase 1: Docusaurus i18n & Translation (Chapters 1-4 Roman Urdu)**: Configured Docusaurus for multi-language support and translated initial book content.
*   **Docusaurus Build Fixes**: Resolved JSON parsing errors and broken links, ensuring the website builds successfully for both English and Roman Urdu.
*   **FastAPI RAG Chatbot Backend**:
    *   Designed and implemented the core backend folder structure.
    *   Developed a Markdown loader for Docusaurus content.
    *   Created a chunking and embedding pipeline using OpenAI.
    *   Integrated Qdrant for vector storage and retrieval.
    *   Implemented the AI Agent logic for contextual question answering.
    *   Created a FastAPI endpoint (`/api/v1/chat`) to expose the chatbot functionality.
    *   Developed a script (`scripts/index_book.py`) to index the textbook content into Qdrant.

What's next?

**1. Step-by-step instructions to test the `/api/v1/chat` endpoint locally**

To test the FastAPI RAG AI Agent chatbot locally, follow these steps:

**Prerequisites:**

*   Python 3.8+ installed.
*   `pip` (Python package installer).
*   Docker (recommended for running Qdrant locally) or a local Qdrant instance.

**Instructions:**

1.  **Navigate to the project root directory:**
    ```bash
    cd D:\coding\GIAIC\Q4_GIAIC\panavarsity-urdu\sir-ameen_sir-aneeq\humanoid-robot-book
    ```

2.  **Install Python Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up Environment Variables:**
    *   Create a `.env` file in the project root (if you don't have one).
    *   Add your OpenAI API key and Qdrant connection details. For a local Qdrant, `QDRANT_HOST` will be `localhost` (or the Docker container IP), and `QDRANT_PORT` will be `6333`. `QDRANT_API_KEY` is usually not needed for local.
    ```env
    OPENAI_API_KEY="YOUR_OPENAI_API_KEY_HERE"
    QDRANT_HOST="localhost"
    QDRANT_PORT=6333
    # QDRANT_API_KEY="YOUR_QDRANT_CLOUD_API_KEY_HERE" # Uncomment if using Qdrant Cloud
    ```

4.  **Start Qdrant (if not already running):**
    *   **Using Docker (Recommended):**
        ```bash
        docker run -p 6333:6333 -p 6334:6334 -v $(pwd)/qdrant_data:/qdrant/storage qdrant/qdrant
        ```
        This command starts a Qdrant container, maps ports 6333 (gRPC) and 6334 (HTTP), and mounts a volume for persistent storage.

    *   **Alternatively, if you have a local Qdrant executable, start it as per its documentation.**

5.  **Index the Textbook Content:**
    *   This step will load the markdown files, chunk them, generate embeddings using OpenAI, and store them in Qdrant.
    *   Ensure your `OPENAI_API_KEY` in `.env` is valid and has billing enabled.
    ```bash
    python scripts/index_book.py
    ```
    *   You should see output indicating documents being processed and vectors being inserted into Qdrant.

6.  **Start the FastAPI Application:**
    ```bash
    uvicorn main:app --reload --port 8000
    ```
    *   The API will be accessible at `http://localhost:8000`.
    *   You can access the OpenAPI (Swagger) documentation at `http://localhost:8000/docs`.

**2. Example `curl` or Postman Requests**

You can use `curl` from your terminal or a tool like Postman/Insomnia to send requests to the `http://localhost:8000/api/v1/chat` endpoint.

**Request Structure:**

*   **Method:** `POST`
*   **URL:** `http://localhost:8000/api/v1/chat`
*   **Headers:** `Content-Type: application/json`
*   **Body (JSON):**
    ```json
    {
      "question": "Your question here",
      "language": "en" // or "ur"
    }
    ```

**Example 1: English Question (Expected Correct Response)**

*   **Question:** "What is Physical AI?"
*   **`curl` Command:**
    ```bash
    curl -X POST "http://localhost:8000/api/v1/chat" \
         -H "Content-Type: application/json" \
         -d '{ "question": "What is Physical AI?", "language": "en" }'
    ```

**Example 2: Roman Urdu Question (Expected Correct Response)**

*   **Question:** "ROS 2 kya hai?" (What is ROS 2?)
*   **`curl` Command:**
    ```bash
    curl -X POST "http://localhost:8000/api/v1/chat" \
         -H "Content-Type: application/json" \
         -d '{ "question": "ROS 2 kya hai?", "language": "ur" }'
    ```

**Example 3: Question with No Relevant Context (Expected Polite Refusal)**

*   **Question:** "What is the capital of France?"
*   **`curl` Command:**
    ```bash
    curl -X POST "http://localhost:8000/api/v1/chat" \
         -H "Content-Type: application/json" \
         -d '{ "question": "What is the capital of France?", "language": "en" }'
    ```

**3. Explain Expected Correct vs. Incorrect Responses**

*   **Expected Correct Response (JSON Structure):**
    ```json
    {
      "answer": "Physical AI focuses on intelligent agents that exist and interact with the real world through a physical body, unlike purely software-based AI. It involves embodiment, perception through sensors, physical action, and cognitive intelligence to process input and achieve goals within its physical context. (Chapter: Physical AI & Embodied Intelligence, Source File: 01-physical-ai-intro/ch01-what-is-physical-ai.md)",
      "sources": [
        "Chapter: Physical AI & Embodied Intelligence, Source File: 01-physical-ai-intro/ch01-what-is-physical-ai.md"
      ]
    }
    ```
    *   `answer`: A string containing the chatbot's response, which should strictly derive from the textbook content. It will include inline citations.
    *   `sources`: A list of strings, where each string details a unique source (Chapter Title, Source File) from which information was retrieved.

*   **Expected Incorrect Response (Polite Refusal - JSON Structure):**
    ```json
    {
      "answer": "I apologize, but I cannot find any relevant information in the textbook to answer your question.",
      "sources": []
    }
    ```
    *   This response will be returned if Qdrant does not find sufficiently relevant chunks for the given question, or if the LLM, even with context, determines it cannot answer *strictly* from that context.
    *   `sources` will be an empty list.

*   **HTTP Status Codes:**
    *   **`200 OK`**: For both correct answers and polite refusals. The distinction is in the `answer` and `sources` fields.
    *   **`422 Unprocessable Entity`**: If the request body is malformed (e.g., missing `question` field).
    *   **`500 Internal Server Error`**: If an unexpected error occurs on the server (e.g., issues with OpenAI API call, Qdrant connection problems not handled by a specific refusal).

**4. Explain Common Runtime Errors and Fixes**

*   **Error: `OPENAI_API_KEY environment variable not set.` or `AuthenticationError`**
    *   **Cause:** Your `OPENAI_API_KEY` is missing from the `.env` file, is incorrect, or your OpenAI account doesn't have an active billing setup.
    *   **Fix:**
        1.  Ensure `OPENAI_API_KEY="YOUR_KEY"` is present and correct in your `.env` file.
        2.  Verify your OpenAI API key on the OpenAI platform.
        3.  Check your OpenAI account for billing issues.

*   **Error: Qdrant client connection issues (`Connection refused`, `Failed to connect to host`)**
    *   **Cause:** The Qdrant service is not running or is not accessible at the specified `QDRANT_HOST` and `QDRANT_PORT` in your `.env` file.
    *   **Fix:**
        1.  Ensure you have started Qdrant (e.g., via Docker `docker run ...` command).
        2.  Verify `QDRANT_HOST` and `QDRANT_PORT` in `.env` match your running Qdrant instance. If using Docker, `localhost` is usually correct from the host machine.
        3.  Check Docker container logs for Qdrant to ensure it started successfully.

*   **Error: Qdrant collection not found (`Collection 'physical-ai-textbook' does not exist`)**
    *   **Cause:** The Qdrant collection (`physical-ai-textbook`) has not been created or indexed.
    *   **Fix:** Run `python scripts/index_book.py` to create the collection and populate it with textbook data. Ensure Qdrant is running before running the indexing script.

*   **Error: `ModuleNotFoundError` or `ImportError` (e.g., `No module named 'app.services.embedding'`)**
    *   **Cause:** Python dependencies are not installed, or there's an issue with the Python path.
    *   **Fix:**
        1.  Ensure all dependencies are installed: `pip install -r requirements.txt`.
        2.  Verify you are running the `uvicorn` command from the project root directory, where `main.py` is located, so Python can correctly resolve `app` as a package.

*   **Error: `Error generating LLM response: Rate limit exceeded`**
    *   **Cause:** You've sent too many requests to the OpenAI API within a short period, exceeding your rate limits.
    *   **Fix:**
        1.  Reduce the frequency of your requests.
        2.  If this is a persistent issue, consider requesting a rate limit increase from OpenAI or upgrading your OpenAI plan.

This comprehensive guide should help you effectively test and debug the FastAPI RAG AI Agent chatbot locally.

What would you like to work on next?

## Outcome

- ✅ Impact: Provided comprehensive verification and testing support, including step-by-step instructions, example requests, expected responses, and common runtime errors with fixes.
- 🧪 Tests: Instructions for manual testing provided, no automated tests generated as per instruction.
- 📁 Files: No new features or files created.
- 🔁 Next prompts: Awaiting user's next specific instruction.
- 🧠 Reflection: Successfully addressed all aspects of the verification and testing support request, providing a clear and actionable guide for the user to validate the RAG chatbot's functionality.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
