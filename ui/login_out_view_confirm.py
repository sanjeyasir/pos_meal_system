import flet as ft
from ui.dashboard_view import dashboard_view
from ui.login_view import login_view

def login_out_view_confirm(page: ft.Page):
    page.title = "Confirm Logout"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.bgcolor = ft.Colors.BLUE_GREY_50

    # Confirmation card
    confirm_card = ft.Card(
        elevation=8,
        content=ft.Container(
            width=400,
            height=300,
            padding=30,
            border_radius=12,
            bgcolor=ft.Colors.WHITE,
            content=ft.Column(
                spacing=20,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.LOGOUT, size=48, color=ft.Colors.RED_700),
                    ft.Text(
                        "Are you sure you want to logout from the portal?",
                        size=18,
                        weight="bold",
                        text_align="center"
                    ),
                    ft.Text(
                        "Any unsaved changes will be lost.",
                        size=14,
                        color=ft.Colors.BLACK54,
                        text_align="center"
                    ),
                    ft.Row(
                        spacing=20,
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            ft.ElevatedButton(
                                "Confirm Logout",
                                bgcolor=ft.Colors.RED_700,
                                color=ft.Colors.WHITE,
                                on_click=lambda e: go_to_login(page),
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(radius=8),
                                    padding=ft.Padding(10, 10, 20, 10)
                                )
                            ),
                            ft.ElevatedButton(
                                "Return to Dashboard",
                                bgcolor=ft.Colors.BLUE_700,
                                color=ft.Colors.WHITE,
                                on_click=lambda e: return_to_dashboard(page),
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(radius=8),
                                    padding=ft.Padding(10, 10, 20, 10)
                                )
                            ),
                        ]
                    )
                ]
            )
        )
    )

    # Functions for buttons
    def go_to_login(page):
        from ui.login_view import login_view
        page.appbar=None
        login_view(page)

    def return_to_dashboard(page):
        dashboard_view(page)

    # Add card to page
    page.controls.clear()
    page.add(
        ft.Container(
            content=confirm_card,
            alignment=ft.alignment.center,
            expand=True
        )
    )
    page.update()
