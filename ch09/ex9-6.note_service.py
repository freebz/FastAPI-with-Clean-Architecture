# 코드 9.6 note/application/note_service.py

from datetime import datetime
from note.domain.note import Tag
--생략--

class NoteService:
    --생략--
    
    def create_note(
        self,
        user_id: str,
        title: str,
        content: str,
        memo_date: str,
        tag_names: list[str] = [],
    ) -> Note:
        now = datetime.now()

        tags = [
            Tag(
                id=self.ulid.generate(),
                name=title,
                updated_at=now,
                created_at=now,
            )
            for title in tag_names
        ]

        note = Note(
            id=self.ulid.generate(),
            user_id=user_id,
            title=title,
            content=content,
            memo_date=memo_date,
            tags=tags,
            created_at=now,
            updated_at=now,
        )

        self.note_repo.save(user_id, note)

        return note