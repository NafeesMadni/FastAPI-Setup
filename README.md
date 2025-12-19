# 🚀 FastAPI Project

This is a **FastAPI** project setup using [uv](https://github.com/astral-sh/uv), a blazing fast Python package manager.

Follow the steps below to get started.

---
## 📦 Requirements

* Python 3.13 (uv handles virtual environments automatically)
* [uv](https://github.com/astral-sh/uv) installed

### Installation

**MacOS/Linux**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## ⚙️ Local Setup Instructions

1. **Clone the repository**

   ```bash
   git clone https://github.com/NafeesMadni/FastAPI-Setup.git
   cd FastAPI-Setup
   ```

2. **Install dependencies**

   ```bash
   uv sync
   ```

3. **Activate the virtual environment** (optional if you run via `uv run`)

   ```bash
   source .venv/bin/activate   # Linux / MacOS
   .venv\Scripts\activate      # Windows
   ```

---

## ▶️ Running the App (Local)

```bash
uv run main.py
```

* App: [http://127.0.0.1:8000](http://127.0.0.1:8000)
* Docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)# FastAPI-Setup
