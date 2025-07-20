# 코드 5.25 user/interface/controllers/user_controller.py

from datetime import datetime
--생략--

class UserResponse(BaseModel):
    id: str
    name: str
    email: str
    created_at: datetime
    updated_at: datetime