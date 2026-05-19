# Flipkart Product Recommender Chatbot with GCP

An end-to-end production-grade, industry-ready AI chatbot designed to recommend products from Flipkart. Built using **LangChain**, **AstraDB**, **Google Cloud Platform (GCP)**, **Streamlit**, and **Flask**.

## 🚀 Features
- **Intelligent Conversational Agent**: Utilizes LangChain to orchestrate the RAG (Retrieval-Augmented Generation) pipeline.
- **High-Performance Vector Search**: Powered by AstraDB for fast and relevant product retrieval.
- **Flexible UI/UX**: Includes a Streamlit interface for interactive user sessions.
- **REST API Support**: Built-in Flask API to serve recommendation queries.
- **Enterprise Monitoring**: Configured with Prometheus for monitoring and metrics.

## 🛠️ Tech Stack
- **Frameworks**: LangChain, Flask, Streamlit
- **Vector Database**: Astra DB (`langchain-astradb`)
- **LLM Integrations**: Groq (`langchain-groq`), Ollama (`langchain-ollama`), HuggingFace (`langchain-huggingface`)
- **Data & PDF Processing**: Pandas, PyPDF, Datasets
- **Monitoring**: Prometheus Client
- **Environment Management**: Python Dotenv, uv

## 📦 Installation & Setup

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/deep1305/Flipkart_Product_Chatbot.git
   cd Flipkart_Product_Chatbot
   ```

2. **Set Up the Environment:**
   Initialize your virtual environment and install the dependencies:
   ```bash
   uv venv
   uv pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   Create a `.env` file in the root directory and configure your credentials:
   ```env
   ASTRA_DB_API_ENDPOINT=your_astradb_endpoint
   ASTRA_DB_APPLICATION_TOKEN=your_astradb_token
   GROQ_API_KEY=your_groq_api_key
   ```

4. **Run the Application:**
   To run the Streamlit chatbot UI:
   ```bash
   streamlit run app.py
   ```
