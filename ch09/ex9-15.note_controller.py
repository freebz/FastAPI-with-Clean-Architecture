# 코드 9.15 note/interface/controllers/note_controller.py

@router.delete("/{id}", status_code=204)
@inject
def delete_note(
    id: str,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    note_service: NoteService = Depends(Provide[Container.note_service]),
):
    note_service.delete_note(
        user_id=current_user.id,
        id=id,
    )