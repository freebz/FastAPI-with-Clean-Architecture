# 코드 7.11 user/interface/controllers/user_controller.py

from common.auth import get_admin_user
--생략--

@router.get("")
@inject
def get_users(
    page: int = 1,
    items_per_page: int = 10,
    current_user: CurrentUser = Depends(get_admin_user),
    user_service: UserService = Depends(Provide[Container.user_service]),
):
--생략--