import os
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File,Request
from rag import upload_document, search_chunk
from pydantic import BaseModel
import requests
from linebot.v3.messaging import (Configuration, ApiClient, MessagingApi, TextMessage, ReplyMessageRequest)
from linebot.v3.webhook import WebhookHandler
from linebot.v3.webhooks import MessageEvent, TextMessageContent
load_dotenv()

app=FastAPI()
model='paultimothymooney/Qwen2.5-7B-Instruct-Q4_K_M-GGUF'
Upload_dir='uploads'

os.makedirs(Upload_dir,exist_ok=True)

chat_history = {}
@app.get('/')
async def root():
    return {'message':'Welcome to the Line RAG API'}

@app.post('/upload')
async def upload(file:UploadFile=File(...)):
    file_path=os.path.join(Upload_dir,file.filename)
    with open(file_path,'wb') as f:
        f.write(await file.read())
    result=upload_document(file_path)
    return {'message':result}

def generate_response(query, user_id='default_user'):

    relevant_chunks=search_chunk(query)
    print("RELEVANT CHUNKS:", relevant_chunks)
    if not relevant_chunks:
        return "ไม่พบข้อมูลจากเอกสารที่อัปโหลด กรุณาอัปโหลดเอกสารก่อน"
    context='\n'.join(relevant_chunks)
    history=chat_history.get(user_id,[])
    history_text='\n'.join(history[-6:])
        # You are a helpful assistant. Answer in the same language as the question. Use the following context to answer the question. If you don't know the answer, just say that you don't know, don't try to make up an answer.\n

    prompt=f"""
    Chat History:\n{history_text}\n\n
    Context:\n{context}\n\n
    Question:{query}\n
    Answer:"""
    response=requests.post(
        "http://127.0.0.1:8080/completion",
        json={
            "prompt": prompt,
            "n_predict": 256,
            "temperature": 0.2,
            "stop": ["Question:", "Context:"]
        },
        timeout=300)
    result=response.json()

    chat_history.setdefault(user_id,[])
    chat_history[user_id].append(f"Question: {query}")
    chat_history[user_id].append(f"Assistant:{result["content"].strip()}")
    return result["content"].strip()

class QueryRequest(BaseModel):
    message:str
@app.post('/query')
async def query(request:QueryRequest):
    query=request.message
    if not query:
        return {'error':'Query is required.'}
    answer=generate_response(query, user_id='test_user')
    return {'answer':answer}

handler=WebhookHandler(os.getenv('LINE_CHANNEL_SECRET'))
config=Configuration(access_token=os.getenv('LINE_CHANNEL_ACCESS_TOKEN'))

@app.post('/callback')
async def callback(request:Request):
    signature=request.headers.get('X-Line-Signature')
    body=await request.body()
    body_str=body.decode('utf-8')
    handler.handle(body_str,signature)
    return 'OK'

@handler.add(MessageEvent, message=TextMessageContent)
def handle_message(event):
    user_message = event.message.text
    user_id = event.source.user_id
    answer = generate_response(user_message,user_id=user_id)
    with ApiClient(config) as api_client:
        api_instance = MessagingApi(api_client)
        api_instance.reply_message(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text=answer)]
            )
        )