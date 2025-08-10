# 코드 9.21 note/infra/db_models/note.py

class Note(Base):
--생략--
    tags = relationship(
        "Tag",
        secondary=note_tag_association,
        back_populates="notes",
        lazy="joined",
    )

class Tag(Base):
--생략--
    notes = relationship(
        "Note",
        secondary=note_tag_association,
        back_populates="tags",
        lazy="joined",
    )