<div align="center">

# ⚖️ CaseBrief AI
### High-Precision Legal Document Intelligence & Grounded Case Analysis Engine

[![Python Version](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit App](https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Vector Database](https://img.shields.io/badge/ChromaDB-Persistent-black?logo=chroma&logoColor=white)](https://www.trychroma.com/)
[![Embeddings](https://img.shields.io/badge/Embeddings-all--MiniLM--L6--v2-yellow)](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
[![LLM Inference](https://img.shields.io/badge/Inference-Groq%20Cloud-F55036?logo=groq&logoColor=white)](https://groq.com/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

*A specialized, production-minded Retrieval-Augmented Generation (RAG) workspace tailored for litigation analysis, contract review, and case intelligence.*

---

</div>

## 📌 Overview

**CaseBrief AI** is an intelligent legal research workstation engineered to transform dense court filings, deposition transcripts, contracts, and case correspondence into actionable legal intelligence. 

Unlike generic conversational chatbots, CaseBrief AI enforces **strict factual grounding**:
- Every answer is directly tied to **verbatim source quotes**, **document filenames**, and **exact page numbers**.
- Unsupported claims and hallucinations are actively mitigated by semantic chunking and dense vector retrieval.
- The interface features a **Slate Dark Theme** with zero emojis, crisp SVG vector icons, and high-contrast tables designed for extended legal document review.

---

## ⚡ Key Capabilities

### 1. 📁 Modern Legal Ingestion Hub
* **Multi-Format Ingestion**: Supports Adobe PDF (preserves page citations), Microsoft Word (`.docx`), Plain Text (`.txt`), and live Web Articles / Court Opinions (URLs).
* **Rich File Previews**: Live file size calculation, format badges, and inline document title editing.
* **1-Click Test Templates**: Pre-configured sample clauses (*Confidentiality NDA*, *Breach Notice*, *Deposition Excerpt*) for instant testing.
* **Live Telemetry**: Real-time word, character, and estimated vector chunk counters as you type or paste.
* **Post-Ingestion Action Gateway**: Seamless one-click routing to immediate AI research or executive case summary generation upon upload.

### 2. 🔍 AI Legal Q&A & Research Workspace
* **Context-Grounded Q&A**: Asks complex legal questions against your entire document repository.
* **Dual-Pane Interface**: View synthesized legal answers alongside a verified quote pane with expandable citation cards.
* **Pre-Set Legal Inquiries**: Fast-action queries (*Summarize Background*, *Jurisdiction & Venue*, *Financial Remedies & Damages*, *Procedural Posture*).

### 3. 📋 Case Summary & Key Facts
* **Executive Legal Briefs**: Generates structured dispute summaries outlining the material facts, legal theories, and damages claimed.
* **Compare Claims & Defenses**: Structured analysis comparing:
  * **Plaintiff Allegations & Causes of Action**
  * **Defendant Defenses & Denials**
  * **Disputed Facts & Evidentiary Gaps**
* **High-Contrast Data Tables**: Styled comparison tables with clear borders and distinct headers.
* **One-Click Export**: Export generated briefs and claims comparisons directly to Markdown (`.md`) or Plain Text (`.txt`).

### 4. 👥 Extracted Legal Entities & Parties
* Automatic categorisation of extracted case entities:
  * **Litigants & Parties** (Plaintiffs, Defendants)
  * **Companies & Corporate Entities**
  * **Individuals & Witnesses**
  * **Financial Amounts & Liquidated Damages**
  * **Key Dates & Deadlines**
  * **Referenced Agreements & Exhibits**
* Interactive keyword search and category filtering.

### 5. ⏳ Chronological Case Timeline
* Automatically reconstructs event sequences from scattered case documents.
* Visual timeline cards ordered chronologically with dates, event descriptions, and source document citations.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Case Filings: PDF, DOCX, TXT, Web] --> B[Document Loaders & Parser]
    B --> C[Semantic Chunker & Text Splitter]
    C --> D[SentenceTransformers all-MiniLM-L6-v2]
    D --> E[(ChromaDB Vector Store)]
    
    User[User Query] --> F[Embedding Pipeline]
    F --> G[Top-K Semantic Vector Search]
    E --> G
    G --> H[Context-Augmented Legal Prompt]
    H --> I[Groq LLM Engine]
    I --> J[Grounded Answer + Verifiable Citations]
    J --> K[Streamlit Workspace Frontend]
```

---

## 🛠️ Technology Stack

| Component | Technology | Purpose |
| :--- | :--- | :--- |
| **Frontend Framework** | [Streamlit](https://streamlit.io/) | Interactive, responsive legal workspace UI |
| **Design System** | Vanilla CSS (Dark Slate) | High-contrast WCAG AA accessible interface |
| **Vector Database** | [ChromaDB](https://www.trychroma.com/) | Persistent local vector embeddings storage |
| **Embedding Model** | `all-MiniLM-L6-v2` | Fast, dense 384-dimensional semantic embeddings |
| **LLM Inference** | [Groq Cloud](https://groq.com/) | Ultra-low latency legal reasoning (`openai/gpt-oss-120b`) |
| **Document Parsers** | `pypdf`, `python-docx`, `bs4` | Accurate multi-format legal text extraction |
| **Chunking Engine** | `langchain-text-splitters` | Semantic token-aware document segmentation |

---

## 📂 Project Structure

```text
CaseBrief AI/
├── app.py                      # Main Streamlit application entry point & router
├── rag_pipeline.py             # Core RAG engine, ChromaDB manager, and Groq client
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git tracking exclusion rules
├── README.md                   # Project documentation
│
├── components/                 # Modular workspace frontend views
│   ├── overview.py             # Dashboard, quick-start guide, and document metrics
│   ├── document_library.py     # Upload hub, file inspector, and document ledger
│   ├── research_workspace.py   # AI legal Q&A and citation verification pane
│   ├── case_analysis.py        # Executive summary, claims analysis, and entity cards
│   ├── timeline_view.py        # Chronological event reconstruction
│   ├── settings_view.py        # System health diagnostics and latency test
│   ├── sidebar.py              # Persistent navigation engine & collection stats
│   └── ui_helpers.py           # CSS design system, typography tokens, and SVG icons
│
├── assets/                     # Visual assets & brand media
│   └── logo.png                # Application logo
│
├── uploads/                    # Temporary staged uploads (git-ignored)
└── local_chroma_db/            # Persistent ChromaDB vector collections (git-ignored)
```

---

## 🚀 Quick Start Guide

### Prerequisites
* **Python**: `3.10` or higher
* **Groq API Key**: A free API key from [Groq Cloud Console](https://console.groq.com)

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/CaseBrief-AI.git
cd "CaseBrief AI"
```

### 2. Create and Activate a Virtual Environment
```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the project root directory:
```bash
# Windows (PowerShell)
New-Item .env

# macOS / Linux
touch .env
```
Open `.env` in any text editor and supply your Groq API key:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### 5. Launch CaseBrief AI
```bash
streamlit run app.py
```
Open your browser at **`http://localhost:8501`** to access the workstation.

---

## 🔒 Security, Privacy & Legal Ethics

* **Local Vector Storage**: All vector embeddings are stored locally on your machine in `./local_chroma_db`. Your documents are never indexed in external third-party vector databases.
* **No Secret Exposure**: API keys and environment configurations are stored strictly in `.env` and are completely suppressed from the frontend interface.
* **Legal AI Disclaimer**: *CaseBrief AI is an informational legal document intelligence tool designed to assist legal research. It does not provide legal advice, form an attorney-client relationship, or substitute for formal analysis by a licensed attorney.*

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.
