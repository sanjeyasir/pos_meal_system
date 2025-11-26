import flet as ft

def main_view(page: ft.Page, controller):
    page.title = "Flet MVC App"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    name_field = ft.TextField(label="Enter Name")
    result_text = ft.Text()
    user_list = ft.Column()

    def add_user(e):
        if controller.add_user(name_field.value):
            result_text.value = "User added!"
            refresh_users()
        else:
            result_text.value = "Please enter a valid name."
        page.update()

    def refresh_users():
        user_list.controls.clear()
        for user in controller.list_users():
            user_list.controls.append(ft.Text(f"{user[0]} - {user[1]}"))
        page.update()

    page.add(
        name_field,
        ft.ElevatedButton(text="Add User", on_click=add_user),
        result_text,
        ft.Text("User List:"),
        user_list
    )

    refresh_users()