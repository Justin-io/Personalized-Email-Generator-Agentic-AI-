
# ✉️ **Personalized Email Generator (Agentic AI)**

![License](https://img.shields.io/badge/License-MIT-green.svg) ![Python](https://img.shields.io/badge/Backend-FastAPI-blue.svg) ![React](https://img.shields.io/badge/Frontend-Next.js-black.svg) ![AI](https://img.shields.io/badge/AI-OpenRouter%20%2F%20Llama%203-purple.svg)

> **A "Deep MVP" designed to generate hyper-personalized, high-conversion sales emails by autonomously researching prospects using DuckDuckGo and analyzing them with Llama 3 (via OpenRouter).**

---

## 🏗️ **Architecture Overview**

The system follows a modern **Agentic Workflow**:

```mermaid
graph TD
    User[👤 User] -->|1. Submit URL & Product| UI["🖥️ Frontend (Next.js)"]
    UI -->|2. REST API Request| API["⚙️ Backend (FastAPI)"]
    
    subgraph "Backend Intelligence"
        API -->|3. Trigger Research| Agent[🕵️ Research Agent]
        Agent -->|4. Search ("site:linkedin.com")| DDG[🦆 DuckDuckGo Search]
        DDG -->|5. Raw HTML/Snippets| Agent
        Agent -->|6. Profile Extraction| LLM["🧠 OpenRouter (Llama 3.2)"]
        
        API -->|7. Generate Strategy| LLM
        LLM -->|8. Create Icebreaker & Draft| Email[📧 Email Content]
    end
    
    Email -->|9. Returns JSON| UI
    UI -->|10. Displays Email| User
```

1.  **Frontend**: A clean, responsive dashboard built with **Next.js** and **Tailwind CSS**.
2.  **Backend**: A high-performance **FastAPI** server that orchestrates the AI workflows.
3.  **Research Engine**: A non-API dependent scraper using `duckduckgo_search` to find prospect details (Work history, recent posts, company info).
4.  **Intelligence Layer**: Powered by **OpenRouter**, leveraging the **Llama 3.2 3B Instruct** model for fast, free, and efficient reasoning.

---

## 🚀 **Key Features**

*   **🔍 Autonomous Research**: No LinkedIn API required. The system intelligently searches the web for the prospect's public footprint.
*   **🛡️ Hallucination Guardrails**: Implements strict prompting rules to prevent "making up" facts about the sender or prospect.
*   **🧱 Challenger Sale Framework**: Emails are structured to *Teach, Tailor, and Take Control*.
*   **🛠️ Robust Fallbacks**:
    *   *Name Inference*: Derives names from URLs (`/in/justin-alexia` -> "Justin Alexia") if metadata is missing.
    *   *Anti-Garbage Filter*: Automatically ignores "Sign In", "Wikipedia", and "Encyclopedia" results to focus on real profiles.
    *   *Retry Logic*: Handles API rate limits (429) gracefully with exponential backoff.
*   **💸 100% Free Stack**: Uses specific free-tier models and open-source search tools (NO expensive subscriptions needed).

---

## 🛠️ **Tech Stack**

### **Frontend**
*   **Framework**: Next.js 14 (React)
*   **Styling**: Tailwind CSS
*   **Icons**: Lucide React
*   **State**: React Hooks

### **Backend**
*   **Runtime**: Python 3.11+
*   **Framework**: FastAPI
*   **Server**: Uvicorn
*   **AI SDK**: OpenAI (Client for OpenRouter)
*   **Search**: DuckDuckGo Search (`ddgs`)

---

## 🚦 **Getting Started**

### **1. Prerequisites**
*   Python 3.10 or higher
*   Node.js 18 or higher

### **2. Cloning & Local Setup**
*Note: This project is configured to run locally without Git if preferred.*

#### **Backend Setup**
```bash
cd backend
python -m venv backend_env
source backend_env/bin/activate  # Windows: backend_env\Scripts\activate

# Install dependencies (lightweight, no heavy ML libs)
pip install -r requirements.txt
```

**Configuration**:
Create a `.env` file in `backend/`:
```bash
OPENROUTER_API_KEY=your_key_here
# Optional defaults (pre-configured in code, but can be overridden)
OPENROUTER_MODEL=meta-llama/llama-3.2-3b-instruct:free
```

**Run Server**:
```bash
uvicorn app.main:app --reload --port 8000
```

#### **Frontend Setup**
```bash
cd frontend
npm install
npm run dev
```
Open [http://localhost:3000](http://localhost:3000) to access the Generator.

---

## 📖 **Platform Usage Guide**

### **Step 1: Input Targets**
*   **LinkedIn URL**: Paste the prospect's profile link (e.g., `https://linkedin.com/in/justinalexia`).
*   **Product Name**: Your software/service (e.g., "ECOM Optimizer").
*   **Value Proposition**: One clear sentence on how you solve their pain (e.g., "We automate inventory to save 10 hours a week").

### **Step 2: Analysis**
*   Click **"Generate Magic"**.
*   The system performs a live search (watch your terminal for logs: `Researching prospect...`).
*   It filters out noise (e.g., "Logitech", "Microsoft Support" pages).
*   It extracts the Name, Role, and Company.

### **Step 3: Result**
*   **Icebreaker**: A non-creepy, relevant opening line based on their public activity or role.
*   **Email Body**: A complete cold email draft ready to copy.

---

## 📂 **Project Directory**

```bash
personalized-email-generator/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # Endpoints (generator.py)
│   │   ├── core/            # Config & Settings
│   │   ├── models/          # Pydantic Schemas
│   │   ├── services/
│   │   │   ├── llm_inference.py  # OpenRouter/Llama3 Logic
│   │   │   └── research.py       # DuckDuckGo Extraction
│   ├── requirements.txt
│   └── .env                 # Secrets (Ignored)
│
├── frontend/
│   ├── src/app/             # Next.js Pages
│   └── package.json
│
└── .gitignore               # Security & cleanup rules
```

---

<center>
  <sub>Built with ❤️ by <b>Justin Alexia</b>. Check out my portfolio at <a href="https://justinalexia.vercel.app">justinalexia.vercel.app</a>.</sub>
</center>
