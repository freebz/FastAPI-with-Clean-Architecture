# 코드 9.12 note/interface/controllers/note_controller.py

class GetNotesResponse(BaseModel):
    total_count: int
    page: int
    notes: list[NoteResponse]

@router.get("", response_model=GetNotesResponse)
@inject
def get_notes(
    page: int = 1,
    items_per_page: int = 10,
    current_user: CurrentUser = Depends(get_current_user),
    note_service: NoteService = Depends(Provide[Container.note_service]),
):
    total_count, notes = note_service.get_notes(
        user_id=current_user.id,
        page=page,
        items_per_page=items_per_page,
    )

    res_notes = []
    for note in notes:
        note_dict = asdict(note)
        note_dict.update({"tags": [tag.name for tag in note.tags]})
        res_notes.append(note_dict)
    
    return {
        "total_count": total_count,
        "page": page,
        "notes": res_notes,
    }