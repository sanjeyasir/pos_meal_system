import flet as ft
from ui.dashboard_view import dashboard_view
from controllers.user_controller import UserController

def login_view(page: ft.Page):
    page.controls.clear()
    page.title = "🪴Hayleys Eco Solutions Meal Management System"

    # --- Error message box (hidden initially) ---
    error_box = ft.Container(
        visible=False,
        padding=10,
        bgcolor=ft.Colors.RED_100,
        border_radius=8,
        content=ft.Text("", color=ft.Colors.RED_900, size=14, weight="bold")
    )

    # --- Status for fingerprint ---
    status_text = ft.Text("Waiting for fingerprint...", size=14, color=ft.Colors.BLUE_700)

    async def handle_fingerprint(data):
        try:
            
            if isinstance(data, bytes):
                data = data.decode("utf-8")

            payload = data.strip()
            print("Fingerprint POST recieved ->", payload)

            if not payload:
                print("❌ Empty fingerprint payload")
                error_box.content.value = "❌ Invalid fingerprint input"
                error_box.visible = True
                page.update()
                return

            # Clean payload
            payload = payload.replace("\\t", "\t")
            parts = payload.split("\t")

            # Extract employee information
            page.current_emp_id = parts[0] if len(parts) > 0 else None
            page.current_name = parts[1] if len(parts) > 1 else None
            page.current_designation = parts[2] if len(parts) > 2 else None

            print(
                f"EmpID: {page.current_emp_id}, "
                f"Name: {page.current_name}, "
                f"Designation: {page.current_designation}"
            )

            # Create controller instance
            controller = UserController()

            # Validate employee exists
            outcome = controller.get_userexists(page.current_emp_id)
            exists = outcome.get("message")
        
            if exists is True:
                page.category_name = outcome.get("outcome")[5]
                page.controls.clear()
                dashboard_view(page)
            else:
                error_box.content.value = (
                    f"❌ Unknown employee: {page.current_emp_id} - {page.current_name}"
                )
                error_box.visible = True

            page.update()

        except Exception as e:
            # Print complete error log
            import traceback
            traceback.print_exc()

            error_box.content.value = f"❌ Unexpected error: {str(e)}"
            error_box.visible = True
            page.update()

    page.handle_fingerprint = handle_fingerprint

    # --- Manual login fields ---
    username = ft.TextField(label="Username", width=300)
    password = ft.TextField(label="Password", password=True, can_reveal_password=True, width=300)

    def do_login(e):
        # Dummy auth
        if username.value == "admin" and password.value == "admin":
            page.current_emp_id = "1"
            page.current_name = "Admin"
            page.current_designation = "Admin"

            controller = UserController()
            outcome = controller.get_userexists(page.current_emp_id)
            page.category_name = outcome.get("outcome")[5]

            page.controls.clear()
            dashboard_view(page)
        else:
            # Show manual login error in container
            error_box.content.value = "❌ Invalid username or password"
            error_box.visible = True
            password.value = ""
        page.update()

    # --- Login card ---
    login_card = ft.Card(
        elevation=5,
        shape=ft.RoundedRectangleBorder(radius=12),
        content=ft.Container(
            padding=40,
            width=400,
            content=ft.Column(
                spacing=20,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.RESTAURANT_MENU, size=48, color=ft.Colors.BLUE_700),
                    ft.Text("Hayleys Eco Solutions", size=26, weight="bold", text_align="center"),
                    ft.Text("Meal Management System", size=18, color=ft.Colors.BLACK54, text_align="center"),

                    # 🔥 Error Box (always in UI, visible only when needed)
                    error_box,

                    username,
                    password,

                    ft.ElevatedButton(
                        "Login",
                        width=180,
                        height=50,
                        bgcolor=ft.Colors.BLUE_700,
                        color=ft.Colors.WHITE,
                        on_click=do_login,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
                    ),

                    # Divider
                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=10,
                        controls=[
                            ft.Container(height=1, bgcolor=ft.Colors.BLACK12, expand=True),
                            ft.Text("Or", size=14, color=ft.Colors.BLACK45),
                            ft.Container(height=1, bgcolor=ft.Colors.BLACK12, expand=True),
                        ]
                    ),

                    # Scan Finger button
                    ft.ElevatedButton(
                        content=ft.Column(
                            spacing=5,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(ft.Icons.FINGERPRINT, size=40, color=ft.Colors.WHITE),
                                ft.Text("Scan Finger", size=16, color=ft.Colors.WHITE),
                            ]
                        ),
                        width=200,
                        height=80,
                        bgcolor=ft.Colors.BLUE_700,
                        on_click=lambda _: None,  # No need for real click logic
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                    ),

                    status_text
                ]
            )
        )
    )

    page.add(
        ft.Container(
            expand=True,
            alignment=ft.alignment.center,
            content=login_card
        )
    )
    page.update()

