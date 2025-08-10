# 코드 9.13 note/interface/controllers/note_controller.py

@router.get("/{id}", response_model=NoteResponse)
@inject
def get_note(
    id: str,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    note_service: NoteService = Depends(Provide[Container.note_service]),
):
    note = note_service.get_note(
        user_id=current_user.id,
        id=id,
    )

    response = asdict(note)
    response.update({"tags": [tag.name for tag in note.tags]})

    return response