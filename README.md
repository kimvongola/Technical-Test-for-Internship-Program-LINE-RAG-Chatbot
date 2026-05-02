# Technical-Test-for-Internship-Program-LINE-RAG-Chatbot
นายกษิดิษฐ์ รังสีวิจิตรประภา 2026

Video Link : [https://youtu.be/g0Ly7rzXZdI](https://youtu.be/g0Ly7rzXZdI)
## Installation

### 1. Clone the repository

```bash
git clone https://github.com/kimvongola/Technical-Test-for-Internship-Program-LINE-RAG-Chatbot.git
cd <your-project-folder>
```
### 2. Create a virtual environment
```bash
python -m venv .venv
```
### 3. Activate the virtual environment

**For Windows:**
```bash
.venv\Scripts\activate
```
**For macOS/Linux:**
```bash
source .venv/bin/activate
```
### 4. Install dependencies
```bash
pip install -r requirement.txt
```
### 5. Create a .env file
Create a .env file in the project root and add your LINE credentials:
```bash
LINE_CHANNEL_SECRET=your_channel_secret
LINE_CHANNEL_ACCESS_TOKEN=your_channel_access_token
```
### 6. Run the API server
```bash
uvicorn main:app --reload
```
### 7. Open the API
**Go to:**
```bash
http://127.0.0.1:8000
```
## Environment Setup

This project uses environment variables to store sensitive credentials such as LINE Messaging API keys.

### 1. Create a `.env` file

Create a file named `.env` in the root directory of the project.

**Example:**

```env
LINE_CHANNEL_SECRET=your_line_channel_secret
LINE_CHANNEL_ACCESS_TOKEN=your_line_channel_access_token
```
### 2. Get LINE API credentials

Go to the LINE Developers Console and create a Messaging API channel.

**You will need:**

* LINE_CHANNEL_SECRET
* LINE_CHANNEL_ACCESS_TOKEN
  
### 3. Verify .env loading

The project loads environment variables using python-dotenv.

**Example from the code:**
```bash
from dotenv import load_dotenv
load_dotenv()
```
## Execution
### 1. Start the LLM server

This project uses `llama.cpp` as the local LLM server.

**Run the server:**

```bash
./build/bin/llama-server -m openthaigpt-Q4_K_M.gguf
```
By default, the server runs on:
```
http://127.0.0.1:8080
```
### 2. Start the FastAPI server

Run the FastAPI application:
```bash
uvicorn main:app --reload
```
The API server will run on:
```
http://127.0.0.1:8000
```
### 3. Test the API

**Open your browser:**
```
http://127.0.0.1:8000
```

Swagger API documentation:
```
http://127.0.0.1:8000/docs
```
## API Reference
### Base URL
```
http://127.0.0.1:8000
```
### 1. Health Check
**Endpoint:**
```http
GET /
```

**Description**

Check if the API server is running.

**Response:**
```json
{
  "message": "Welcome to the Line RAG API"
}
```
### 2. Upload Document
**Endpoint:**
```http
POST /upload
```

**Description**

Upload and index a document for retrieval.

Supported file types:

* pdf
* txt
* csv

**Request**
  
Content-Type:
```
multipart/form-data
```

### 3. Query Endpoint
**Endpoint:**
```http
POST /query
```

**Description**

Send a question to the RAG system.

The system searches relevant document chunks, builds context, sends prompt to the LLM and returns generated response

**Request Body:**
```json
{
  "message": "What is this document about?"
}
```
**Response:**
```json
{
  "answer": "Generated response from the RAG system"
}
```

### 4. LINE Webhook Callback
**Endpoint:**
```http
POST /callback
```

**Description**

Webhook endpoint used by the LINE Messaging API.

Receives messages from LINE users and returns AI-generated responses.
