import flet as ft
from ui.user_view import user_view
from ui.meal_create_view import meal_create_view

def dashboard_view(page: ft.Page):
    # --- CONTENT AREA ---
    content_area = ft.Container(
        expand=True,
        content=ft.Column(expand=True, scroll=ft.ScrollMode.AUTO)
    )

    # --- DRAWER HANDLER ---
    def open_drawer(e):
        if page.drawer:
            page.drawer.open = True
            page.update()

    def handle_drawer_selection(e):
        selected_index = e.control.selected_index

        if selected_index == 0:  # User Management
            meal_create_view(page, content_area)

        elif selected_index == 1:  # Meal Management
            # from ui.login_view import login_view
            # page.appbar=None
            # login_view(page)
            from ui.login_out_view_confirm import login_out_view_confirm
            page.appbar=None
            login_out_view_confirm(page)


    # --- NAVIGATION DRAWER ---
    page.drawer = ft.NavigationDrawer(
        controls=[
            ft.Container(height=40),
            ft.Text("Navigation Menu", size=18, weight="bold", text_align="center"),
            ft.Divider(),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.PERSON, label="Meal Management"
            ),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.LOGOUT, label="Logout"
            ),
        ],
        on_change=handle_drawer_selection,
    )

    # --- APP BAR ---
    page.appbar = ft.AppBar(
        title=ft.Text("🪴Hayleys Eco Solution Meal Management System"),
        leading=ft.IconButton(icon=ft.Icons.MENU, on_click=open_drawer),
        bgcolor=ft.Colors.GREEN,
        color=ft.Colors.WHITE,
    )
    page.title = "🪴Hayleys Eco Solutions Meal Management System"
    # --- LAYOUT ---
    page.controls.clear()
    page.add(content_area)
    
    page.update()

    # Load default view
    meal_create_view(page, content_area)




