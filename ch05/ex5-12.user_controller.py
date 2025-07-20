# 코드 5.12 user/interface/controllers/user_controller.py

@router.get("")
@inject
def get_users(
    user_service: UserService = Depends(Provide[Container.user_service]),
):
    users = user_service.get_users()

    return {
        "users": users,
    }