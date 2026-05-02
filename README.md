# Technical-Test-for-Internship-Program-LINE-RAG-Chatbot
นายกษิดิษฐ์ รังสีวิจิตรประภา 2026
Video Link : [https://youtu.be/g0Ly7rzXZdI](https://youtu.be/g0Ly7rzXZdI)
## Installation

### 1. Clone the repository

```bash
git clone <your-repository-link>
cd <your-project-folder>
```
### 2. Create a virtual environment
```bash
python -m venv .venv
```
### 3. Activate the virtual environment

For Windows:
```bash
.venv\Scripts\activate
```
For macOS/Linux:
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
Go to:
```bash
http://127.0.0.1:8000
```
