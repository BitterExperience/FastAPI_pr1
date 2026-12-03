from sqladmin import ModelView



from app.models.user import UserModel
# from app.models.author import AuthorModel
# from app.models.book import BookModel


class AdminModelView(ModelView):
    def is_accessible(self, request):
        return request.session.get("is_admin", False)

    def is_visible(self, request):
        return self.is_accessible(request)


class UserPanel(AdminModelView, model=UserModel):
    column_list = [UserModel.username, UserModel.email, UserModel.role, UserModel.is_active]
    column_details_exclude_list = [UserModel.hashed_password]
    name = "Пользователь"
    name_plural = "Пользователи"
    icon = "fa-solid fa-user"


