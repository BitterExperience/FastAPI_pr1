from sqladmin.authentication import AuthenticationBackend
from starlette.requests import Request

from app.db.session import session
from app.crud.user import read_user_by_username_db
from app.security.password import verify_password


class AdminAuth(AuthenticationBackend):
    async def login(self, request: Request) -> bool:
        form = await request.form()
        username, password = form["username"], form["password"]
        async with session() as async_session:
            user = await read_user_by_username_db(username, async_session)
            if not user:
                return False
            if user.role != "admin" or not verify_password(password, user.hashed_password):
                return False
            request.session.update({"is_admin": True})
            return True

    async def authenticate(self, request: Request) -> bool:
        return request.session.get("is_admin", False)

    async def logout(self, request: Request) -> bool:
        request.session.clear()
        return True