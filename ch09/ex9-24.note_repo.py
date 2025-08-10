# 코드 9.24 note/infra/repository/note_repo.py

class NoteRepository(INoteRepository):
--생략--
    
    def delete(self, user_id: str, id: str):
        with SessionLocal() as db:
            self.delete_tags(user_id, id)

            note = db.query(Note).filter(
                Note.user_id == user_id, Note.id == id
            ).first()
            if not note:
                raise HTTPException(status_code=422)
            
            db.delete(note)
            db.commit()