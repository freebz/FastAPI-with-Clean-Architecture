# 코드 9.25 note/infra/repository/note_repo.py

class NoteRepository(INoteRepository):
--생략--
    
    def get_notes_by_tag_name(
        self,
        user_id: str,
        tag_name: str,
        page: int,
        items_per_page: int,
    ) -> tuple[int, list[NoteVO]]:
        with SessionLocal() as db:
            tag = db.query(Tag).filter_by(name=tag_name).first()

            if not tag:
                return 0, []
            
            query = (
                db.query(Note)
                # .options(joinedload(Note.tags))
                .filter(
                    Note.user_id == user_id,
                    Note.tags.any(id=tag.id),
                )
            )

            total_count = query.count()
            notes = (
                query.offset((page - 1) * items_per_page).limit(items_per_page).all()
            )
        
        note_vos = [NoteVO(**row_to_dict(note)) for note in notes]

        return total_count, note_vos
