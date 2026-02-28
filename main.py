from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import List

app=FastAPI()

notes_db=[]
#Pydantic model
class Note(BaseModel):
    title:str
    content:str
#Root
@app.get("/")
def home():
    return{"message":"Welcome to Notes API"}
#Create note
@app.post("/notes")
def create_note(note:Note):
    note_id=len(notes_db)+1
    new_note={"id":note_id,**note.dict()}
    notes_db.append(new_note)
    return new_note

#get all notes
@app.get("/notes")
def get_notes():
    return notes_db

#Get Single note
@app.get("/note/{note_id}")
def get_note(note_id:int):
    for note in notes_db:
        if note["id"]==note_id:
            return note
    raise HTTPException(status_code=404,detail="Note not found")

#Delete Note
@app.delete("/note/{note_id}")
def delete_note(note_id:int):
    for note in notes_db:
        if note["id"]==note_id:
            notes_db.remove(note)
            return {"message":"Not deleted"}
    raise HTTPException(status_code=404,detail="Note not found")