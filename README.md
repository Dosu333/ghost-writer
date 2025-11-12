# 🧩 Personal AI Writing Orchestrator

### ✨ Overview

This project is an **AI-powered content creation pipeline** built with **LangChain**. It uses a **multi-agent architecture** where each agent specializes in a different part of the writing process — from **research and ideation** to **drafting, critique, and publication**.

The system is designed to write **authentic, high-quality LinkedIn posts** in the style and voice of **Oladosu Larinde**, using both web intelligence and personal memory for context.

---

### 🚀 Architecture

#### 🧭 Orchestrator (Controller Agent)

The central brain of the system — coordinates all other agents and ensures smooth information flow.
It takes a user prompt, delegates tasks, and compiles the final output.

#### 🧠 Research Agent (`research_tool`)

Retrieves **relevant insights** from:

* A **personal vector store** (built from previous posts, CVs, stories, and notes)
* **The web** (for fresh, high-quality information)
  This gives the writer rich and grounded context for each post.

#### ✍️ Writer Agent (`writer_tool`)

Generates a **LinkedIn post draft** using:

* The user’s prompt
* Research findings
  The writer captures Oladosu’s authentic voice — conversational, emotionally intelligent, and reflective.

#### 🧐 Critic Agent (`critic_tool`)

Reviews the draft with a critical lens.
It ensures:

* Smooth flow and clarity
* Engaging hooks
* Emotional connection
* Professional polish

The critic returns an improved version of the post ready for publication.

#### 💾 Publisher Tool (`save_post_to_docx`)

Saves the final post to a **.docx file** with proper formatting and a clean title.
Useful for archiving or scheduling future posts.

#### 🧩 Context Retriever (`retrieve_personal_info`)

Pulls relevant snippets from personal memory (vector store).
Helps the agents maintain consistency with Oladosu’s writing tone and past experiences.

---

### ⚙️ Key Features

* 🧩 **Multi-Agent Coordination** – Agents act as specialized experts working together.
* 🔍 **Retrieval-Augmented Generation (RAG)** – Combines personal data and web context.
* 🗣️ **Personalized Writing Style** – Mimics the tone, rhythm, and style of the user.
* 🧠 **Memory Integration** – Access to previous posts and projects to maintain voice.
* 📄 **Automatic Publishing** – Saves polished posts as shareable `.docx` files.
* 💬 **Engaging CLI Experience** – Friendly prompts and emoji feedback for usability.

---

### 🏗️ Tech Stack

* **Python 3.11+**
* **LangChain**
* **LangGraph**
* **Gemini LLMs**
* **Chroma (Vector Store)**
* **Python-Docx** (for saving posts)
* **Tools** for inter-agent communication

---

### 💡 Example Flow

```bash
✨ Welcome to the LinkedIn Post Generator! ✨
Share your idea or topic, and watch your post come to life.

📝 Enter your post prompt: How I built my first AI writing agent

🚀 Generating your LinkedIn post...
```

**Behind the scenes:**

1. Orchestrator → calls `research_tool`
2. Researcher → gathers insights
3. Writer → drafts the post
4. Critic → refines it
5. Publisher → saves it to `/posts/My_First_AI_Writing_Agent.docx`

---

### 🧠 What Makes This Project Impressive

* It demonstrates **systems thinking** — orchestrating multiple AI agents into a coherent pipeline.
* It combines **retrieval, generation, and tool use** — showcasing advanced LangChain skills.
* It’s **production-ready** — with structured logs, clean interfaces, and modular tools.
* It highlights **personalization and empathy in AI writing**, blending tech with storytelling.

---

### 🔮 Future Improvements

* 🧩 Add a **Style Fine-Tuner** to better capture the user’s tone using previous posts.
* 🗂️ Integrate a **Post History Dashboard** (React frontend) for browsing drafts.
* ☁️ Store all outputs in **cloud storage (Azure Blob / S3)**.
* 🕓 Add **scheduled posting** with Celery or Airflow.

---

### 👨🏽‍💻 Author

**Oladosu Larinde**
Lead Software Engineer
📍 Lagos, Nigeria
🔗 [LinkedIn](https://linkedin.com/in/oladosularinde)
