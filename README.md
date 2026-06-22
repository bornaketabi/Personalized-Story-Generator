# 📚 Next-Gen Modular Multi-LLM Personalized Story Engine

An enterprise-grade Python application built using **Streamlit** that curates and generates adaptive short stories. The project implements a clean separation of concerns and features a context-aware prompt engineering pipeline alongside defensive age-gating guardrails.

---

## 🏗️ Architecture & Core Components

This repository is built using a strict modular architecture to avoid the anti-pattern of cluttered scripting. It splits user interface layout logic cleanly away from background backend API operations:

* **`app.py` (The Presentation Layer):** Handles the visual rendering, active user configurations, and state management via Streamlit dashboards. It uses custom caching to preserve user interaction states across application rerun cycles.
* **`utils.py` (The Core Engine):** Contains the internal business logic. It handles automated secure environment lookup parameters, manages distinct developmental cohort brackets, compiles complex prompt engineering structures, and orchestrates the multi-API server routing pipeline.

---

## 🚀 Key Technical Implementation Details

* **Defensive Age-Gating Pipeline:** Rather than utilizing easily bypassable client-side inputs, the system implements a strict backend check. It dynamically restricts UI genre selectors based on the selected educational milestone (from Kindergarten to Adult) and appends high-priority instruction guardrails directly onto the prompt payload to enforce safety.
* **State-Driven Personalization Loop:** Tracks cached reading records, content affinities, and excluded themes within local memory vectors to automatically construct tailored recommendation blueprints.
* **Multi-API Gateway Orchestration:** Features a unified, centralized routing function (`route_to_llm`) capable of seamlessly dispatching structured payloads across native OpenAI, Google GenAI, Anthropic, Grok, and OpenRouter SDK client layers.
* **Secure Credential Brokerage:** Protects application secrets by isolating private authentication tokens entirely server-side inside hidden environment variables (`.env`), completely eliminating the risk of accidental Git repository credential leaks.

---

## 📦 Local Installation & Setup

Follow these steps to configure your local system workspace and run the application dashboard on your machine:

### 1. Clone the Repository

```bash
git clone [https://github.com/your-username/your-repository-name.git](https://github.com/your-username/your-repository-name.git)
cd your-repository-name
```
