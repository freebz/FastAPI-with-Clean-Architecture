# 코드 9.23 note/infra/repository/note_repo.py

class NoteRepository(INoteRepository):
--생략--
    
    def update(self, user_id: str, note_vo: NoteVO) -> NoteVO:
        with SessionLocal() as db:
            self.delete_tags(user_id, note_vo.id)

            note = (
                db.query(Note)
                .filter(Note.user_id == user_id, Note.id == note_vo.id)
                .first()
            )
            if not note:
                raise HTTPException(status_code=422)
            
            note.title = note_vo.title
            note.content = note_vo.content
            note.memo_date = note_vo.memo_date

            tags: list[Tag] = []
            for tag in note_vo.tags:
                existing_tag = db.query(Tag).filter(Tag.name == tag.name).first()
                if existing_tag:
                    tags.append(existing_tag)
                else:
                    tags.append(
                        Tag(
                            id=tag.id,
                            name=tag.name,
                            created_at=tag.created_at,
                            updated_at=tag.updated_at,
                        )
                    )
            
            note.tags = tags

            db.add(note)
            db.commit()

            return NoteVO(**row_to_dict(note))
    
    def delete_tags(self, user_id: str, id: str):
        with SessionLocal() as db:
            note = db.query(Note).filter(
                Note.user_id == user_id, Note.id == id
            ).first()
            if not note:
                raise HTTPException(status_code=422)
            
            note.tags = []
            db.add(note)
            db.commit()

            unused_tags = db.query(Tag).filter(~Tag.notes.any()).all()
            for tag in unused_tags:
                db.delete(tag)
            
            db.commit()