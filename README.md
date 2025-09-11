# Ollama Demo with Streamlit 🦙

A lightweight demo showing how to use [Ollama](https://ollama.ai) models inside a modern **Streamlit app**.  
Easily run and experiment with custom models locally using containers.

---

## ✨ Features

- 🧩 Streamlit-powered UI for chatting with Ollama models
- 📦 Docker Compose setup for easy deployment
- ⚡ Quick local run with container runtime
- 🔧 Customizable `Modelfile` for model configuration

---

## 📂 Project Structure

```
ollama-demo/
├── model_files/          # Ollama model definitions (Modelfile)
├── streamlit-ollama/     # Streamlit app source
│   ├── app.py            # Main application entrypoint
│   └── requirements.txt  # Python dependencies
├── compose.yaml          # Docker Compose setup
├── LICENSE               # License file
└── README.md             # This file
```

## 📦 Prerequisites

Make sure you have:
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/)
---


## 🚀 Getting Started


1. **Clone this repo**

   ```bash
   git clone https://github.com/mjrgr/ollama-demo.git
   cd ollama-demo
   ```


2. **Start the demo**

   ```bash
   docker compose up -d
   ```


3. **Access Streamlit UI**

    - Open [http://localhost:8501/](http://localhost:8501/) in your browser

    ![Streamlit UI](./doc/streamlit-ui.png)

4. **Clean up**

   ```bash
   docker compose down
   ```

---

## 🧑‍💻 Usage

- Edit the `model_files/Modelfile` to define or tweak your Ollama models.
- Launch the app and interact with the model through the web UI.

---


## ⭐ Acknowledgments

- [Ollama](https://ollama.ai) for model tooling
- [Ollama Models](https://ollama.ai/library) for available models
- [Streamlit](https://streamlit.io) for the interactive UI  
