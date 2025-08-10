# 코드 9.7 note/application/note_service.py

class NoteService:
    --생략--
    
    def update_note(
        self,
        user_id: str,
        id: str,
        title: str | None = None,
        content: str | None = None,
        memo_date: str | None = None,
        tag_names: list[str] | None = [],
    ) -> Note:
        note = self.note_repo.find_by_id(user_id, id)
        if title:
            note.title = title
        if content:
            note.content = content
        if memo_date:
            note.memo_date = memo_date
        if tag_names is not None:
            now = datetime.now()
            note.tags = [
                Tag(
                    id=self.ulid.generate(),
                    name=title,
                    created_at=now,
                    updated_at=now,
                )
                for title in tag_names
            ]
        
        return self.note_repo.update(user_id, note)

    def delete_note(self, user_id: str, id: str):
        return self.note_repo.delete(user_id, id)