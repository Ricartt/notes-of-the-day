from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from app.schemas import JournalRequest
from app.analysis import analyze_text
from app.storage import init_db, save_entry, get_history

app = FastAPI(title="Assistente de Journaling Terapêutico")

init_db()


@app.post("/journal")
def create_journal_entry(entry: JournalRequest):
    analysis = analyze_text(entry.text)
    save_entry(entry.text, analysis)
    return {"analysis": analysis}


@app.get("/journal/history")
def journal_history(limit: int = 10):
    return {"entries": get_history(limit)}

@app.get("/")
def root():
    return {"status": "ok"}
