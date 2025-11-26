import flet as ft
from controllers.user_controller import UserController


def user_view(page: ft.Page, content_area: ft.Container):
    controller = UserController()

    # --- Input fields ---
    name = ft.TextField(label="Name", width=160)
    company = ft.TextField(label="Company", width=160)
    plant = ft.TextField(label="Plant", width=160)
    email = ft.TextField(label="Email", width=200)

    # --- Scrollable user card list ---
    user_cards = ft.Column(spacing=10)

    # --- Snackbar Helper ---
    def show_notification(message, color=ft.Colors.BLUE_700):
        page.snack_bar = ft.SnackBar(
            content=ft.Text(message, color=ft.Colors.WHITE),
            bgcolor=color,
        )
        page.snack_bar.open = True
        page.update()

    # --- Refresh user list ---
    def refresh_users():
        try:
            user_cards.controls.clear()
            users = controller.get_users()
            for u in users:
                user_cards.controls.append(
                    ft.Card(
                        elevation=2,
                        content=ft.Container(
                            padding=12,
                            content=ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Row(
                                        spacing=20,
                                        controls=[
                                            ft.Text(f"ID: {u[0]}", size=12, color=ft.Colors.GREY_600),
                                            ft.Text(f"Name: {u[1]}", weight="bold"),
                                            ft.Text(f"Company: {u[2]}"),
                                            ft.Text(f"Plant: {u[3]}"),
                                            ft.Text(f"Email: {u[4]}"),
                                        ],
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        icon_color=ft.Colors.RED_400,
                                        tooltip="Delete User",
                                        on_click=lambda e, uid=u[0]: delete_user(uid),
                                    ),
                                ],
                            ),
                        ),
                    )
                )
            page.update()
        except Exception as ex:
            show_notification(f"⚠ Error loading users: {ex}", ft.Colors.RED_700)

    # --- Add user ---
    def add_user(e):
        try:
            if not all([name.value, company.value, plant.value, email.value]):
                show_notification("⚠ Please fill all fields", ft.Colors.AMBER_700)
                return

            controller.add_user(name.value, company.value, plant.value, email.value)
            name.value = company.value = plant.value = email.value = ""
            show_notification("✅ User added successfully!", ft.Colors.GREEN_700)
            refresh_users()
        except Exception as ex:
            show_notification(f"⚠ Failed to add user: {ex}", ft.Colors.RED_700)

    # --- Delete user ---
    def delete_user(uid):
        try:
            controller.delete_user(uid)
            show_notification("🗑 User deleted", ft.Colors.GREY_700)
            refresh_users()
        except Exception as ex:
            show_notification(f"⚠ Failed to delete user: {ex}", ft.Colors.RED_700)

    # --- Form section (one horizontal row) ---
    form_section = ft.Container(
        bgcolor=ft.Colors.BLUE_GREY_50,
        border_radius=8,
        padding=ft.padding.all(12),
        margin=ft.margin.only(bottom=10),
        content=ft.Row(
            controls=[
                name,
                company,
                plant,
                email,
                ft.ElevatedButton(
                    text="Add User",
                    bgcolor=ft.Colors.BLUE_700,
                    color=ft.Colors.WHITE,
                    on_click=add_user,
                ),
            ],
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            scroll=ft.ScrollMode.AUTO,  # just in case horizontal overflow happens
        ),
    )

    # --- Scrollable section for user cards ---
    scroll_section = ft.Container(
        expand=True,
        content=ft.ListView(
            controls=[user_cards],
            spacing=10,
            auto_scroll=False,
        ),
        padding=ft.padding.symmetric(horizontal=10),
    )

    # --- Combine layout ---
    content_area.content = ft.Column(
        controls=[
            ft.Text("👤 User Management", size=22, weight="bold"),
            form_section,
            ft.Divider(),
            scroll_section,
        ],
        alignment=ft.MainAxisAlignment.START,
        expand=True,
    )

    content_area.update()
    refresh_users()

