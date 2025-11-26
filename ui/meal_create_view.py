import flet as ft
from controllers.user_controller import UserController
from controllers.meal_controller import MealController
from datetime import date as dt_date, timedelta

def meal_create_view(page: ft.Page, content_area: ft.Container):
    controller = UserController()
    page.title = "🪴Hayleys Eco Solutions Meal Management System"
    controllerMeal = MealController()

    # Dummy employee
    employee = {"name": page.current_name, "role": page.current_designation, "empid":page.current_emp_id}

    # Employee card (clean, no button)
    employee_card = ft.Card(
        elevation=4,
        content=ft.Container(
            padding=20,
            width=300,
            height=120,
            border_radius=10,
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Text(f"Name: {employee['name']}", size=14),
                    ft.Text(f"Role: {employee['role']}", size=14, color=ft.Colors.BLACK54),
                    ft.Text(f"Employee ID: {employee['empid']}", size=14, color=ft.Colors.BLACK54),
                ]
            )
        )
    )

    # navigate to create meal order
    def do_create_meal_order(e):
        from ui.meal_order_view import meal_order_view
        meal_order_view(page, content_area)

    def do_create_meal_recieve(e):
        from ui.meal_recieve_view import meal_recieve_view
        meal_recieve_view(page, content_area)

    action_buttons = ft.Row(
        spacing=40,
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.ElevatedButton(
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=20,
                    controls=[
                        ft.Icon(ft.Icons.RESTAURANT_MENU, size=90, color=ft.Colors.WHITE),
                        ft.Text(
                            "Order Meals\nආහාර ඇණවුම් කරන්න\nஉணவுகளை ஆர்டர் செய்யுங்கள்",
                            size=24,
                            text_align=ft.TextAlign.CENTER,
                            color=ft.Colors.WHITE
                        )
                    ]
                ),
                width=470,
                height=380,
                bgcolor=ft.Colors.BLUE_700,
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=16)),
                on_click=do_create_meal_order,
            ),
            ft.ElevatedButton(
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=20,
                    controls=[
                        ft.Icon(ft.Icons.CHECK_CIRCLE, size=90, color=ft.Colors.WHITE),
                        ft.Text(
                            "Receive Meals\nකෑම ලබාගන්න\nஉணவைப் பெறுங்கள்",
                            size=24,
                            text_align=ft.TextAlign.CENTER,
                            color=ft.Colors.WHITE,
                        )
                    ]
                ),
                width=470,
                height=380,
                bgcolor=ft.Colors.GREEN_700,
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=16)),
                on_click=do_create_meal_recieve
            ),
        ]
    )

    def create_meal_cards():
        # Dates to display
        today = dt_date.today()
        tomorrow = today + timedelta(days=1)
        day_after = today + timedelta(days=2)

        dates_to_show = [
            ("Meals Ordered Today\nආහාර අද ඇණවුම් කර ඇත\nஉணவு இன்று ஆர்டர் செய்யப்பட்டது", today, ft.Icons.EVENT),
            ("Meals Ordered Tomorrow\nකෑම වර්ග හෙට ඇණවුම් කෙරේ\nசாப்பாடு நாளை ஆர்டர்", tomorrow, ft.Icons.EVENT),
            ("Meals Ordered Day After\nපසු දින ඇණවුම් කළ ආහාර\nமறுநாள் ஆர்டர் செய்யப்பட்ட உணவுகள்", day_after, ft.Icons.EVENT)
        ]

        cards = []

        for title, target_date, icon in dates_to_show:
            counts = controllerMeal.get_all_meal_allocations_for_recieved(
                page.current_emp_id,
                target_date
            )

            # If nothing returned:
            if not counts or isinstance(counts, dict) and "error" in counts:
                total = breakfast = lunch = dinner = 0

            else:
                meals = counts["meals_ordered"][0]

                breakfast = meals["Breakfast"]["Ordered"] + meals["Breakfast"]["Recieved"]
                lunch     = meals["Lunch"]["Ordered"]     + meals["Lunch"]["Recieved"]
                dinner    = meals["Dinner"]["Ordered"]    + meals["Dinner"]["Recieved"]

                total = breakfast + lunch + dinner

            cards.append(
                meal_card(title, target_date, total, breakfast, lunch, dinner, icon)
            )

        # Wrap in scrollable Row
        meals_overview_cards = ft.Row(
            spacing=4,
            alignment=ft.MainAxisAlignment.START,
            scroll=ft.ScrollMode.AUTO,
            controls=cards,
        )

        return meals_overview_cards

    def meal_card(title, target_date, total, breakfast, lunch, dinner, icon=ft.Icons.RESTAURANT_MENU):
        return ft.Card(
            content=ft.Container(
                padding=ft.padding.only(top=12, left=12, right=12, bottom=10),  # 👈 bottom padding added
                content=ft.Column(
                    spacing=15,
                    controls=[
                        # Date
                        ft.Text(str(target_date), size=12),

                        # Icon + Title Row
                        ft.Row(
                            spacing=10,
                            controls=[
                                ft.Icon(icon, color=ft.Colors.BLUE_700, size=24),
                                ft.Text(title, size=14),
                            ]
                        ),

                        # Total meals
                        ft.Text(
                            f"Total Meals: {total}",
                            size=16,
                            weight="bold",
                            color=ft.Colors.BLACK87
                        ),

                        # -----------------------------
                        #   Sub Cards (Breakfast/Lunch/Dinner)
                        # -----------------------------
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=12,
                            controls=[
                                # Breakfast
                                ft.Card(
                                    width=95,
                                    height=100,
                                    elevation=5,
                                    shape=ft.RoundedRectangleBorder(radius=12),
                                    color=ft.Colors.GREEN_100,
                                    content=ft.Container(
                                        padding=10,
                                        alignment=ft.alignment.center,
                                        content=ft.Column(
                                            alignment=ft.MainAxisAlignment.CENTER,
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            spacing=6,
                                            controls=[
                                                ft.Icon(ft.Icons.RESTAURANT_MENU,
                                                        color=ft.Colors.GREEN_700, size=30),
                                                ft.Text("Breakfast", size=11, weight="bold",
                                                        text_align="center"),
                                                ft.Text(str(breakfast), size=14, weight="bold")
                                            ]
                                        )
                                    )
                                ),

                                # Lunch
                                ft.Card(
                                    width=95,
                                    height=100,
                                    elevation=5,
                                    shape=ft.RoundedRectangleBorder(radius=12),
                                    color=ft.Colors.RED_100,
                                    content=ft.Container(
                                        padding=10,
                                        alignment=ft.alignment.center,
                                        content=ft.Column(
                                            alignment=ft.MainAxisAlignment.CENTER,
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            spacing=6,
                                            controls=[
                                                ft.Icon(ft.Icons.RESTAURANT_MENU,
                                                        color=ft.Colors.RED_700, size=30),
                                                ft.Text("Lunch", size=11, weight="bold",
                                                        text_align="center"),
                                                ft.Text(str(lunch), size=14, weight="bold")
                                            ]
                                        )
                                    )
                                ),

                                # Dinner
                                ft.Card(
                                    width=95,
                                    height=100,
                                    elevation=5,
                                    shape=ft.RoundedRectangleBorder(radius=12),
                                    color=ft.Colors.ORANGE_100,
                                    content=ft.Container(
                                        padding=10,
                                        alignment=ft.alignment.center,
                                        content=ft.Column(
                                            alignment=ft.MainAxisAlignment.CENTER,
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            spacing=6,
                                            controls=[
                                                ft.Icon(ft.Icons.RESTAURANT_MENU,
                                                        color=ft.Colors.ORANGE_700, size=30),
                                                ft.Text("Dinner", size=11, weight="bold",
                                                        text_align="center"),
                                                ft.Text(str(dinner), size=14, weight="bold")
                                            ]
                                        )
                                    )
                                ),
                            ]
                        )
                    ]
                )
            )
        )

    left_column = ft.Column(
        spacing=10,
        expand=True,  # ~80% width
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            action_buttons,
            create_meal_cards()
        ]
    )

    # Track meal statistics visibility is not needed since always visible
    def meal_stat_card(title, total, breakfast, lunch, dinner, width=260):
        return ft.Card(
            elevation=4,
            content=ft.Container(
                width=width,
                padding=16,
                border_radius=12,
                bgcolor=ft.Colors.BLUE_GREY_50,
                margin=ft.margin.only(bottom=15),   # bottom spacing between cards
                content=ft.Column(
                    spacing=12,
                    controls=[
                        ft.Text(title, size=22, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_GREY_900),
                        ft.Text(f"Total Meals: {total} 🍽️", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_GREY_800),

                        ft.Row(
                            spacing=12,
                            controls=[
                                ft.Icon(ft.Icons.BREAKFAST_DINING, color=ft.Colors.ORANGE_700, size=28),
                                ft.Text(f"Breakfast: {breakfast}", size=18)
                            ]
                        ),
                        ft.Row(
                            spacing=12,
                            controls=[
                                ft.Icon(ft.Icons.LUNCH_DINING, color=ft.Colors.GREEN_700, size=28),
                                ft.Text(f"Lunch: {lunch}", size=18)
                            ]
                        ),
                        ft.Row(
                            spacing=12,
                            controls=[
                                ft.Icon(ft.Icons.DINNER_DINING, color=ft.Colors.RED_700, size=28),
                                ft.Text(f"Dinner: {dinner}", size=18)
                            ]
                        ),
                    ]
                )
            )
        )

    def generate_meal_statistics(emp_id):
        controller = MealController()


        # Fetch by different categories
        requested = controller.get_all_meal_allocations_status(emp_id, "Ordered", None, None)
        recieved  = controller.get_all_meal_allocations_status(emp_id, "Recieved", None, None)
        half_paid = controller.get_all_meal_allocations_status(emp_id, None, "Half Paid", None)
        not_paid  = controller.get_all_meal_allocations_status(emp_id, None, "Not Paid", None)
        free  = controller.get_all_meal_allocations_status(emp_id, None, "Free Meal", None)


        # Compute counts directly
        rq_b, rq_l, rq_d = requested["breakfast"], requested["lunch"], requested["dinner"]
        rc_b, rc_l, rc_d = recieved["breakfast"], recieved["lunch"], recieved["dinner"]
        hp_b, hp_l, hp_d = half_paid["breakfast"], half_paid["lunch"], half_paid["dinner"]
        np_b, np_l, np_d = not_paid["breakfast"], not_paid["lunch"], not_paid["dinner"]
        f_b, f_l, f_d = free["breakfast"], free["lunch"], free["dinner"]

        # Return UI cards
        return [
            meal_stat_card("Total Requested", requested["total"], rq_b, rq_l, rq_d),
            meal_stat_card("Total Recieved", recieved["total"], rc_b, rc_l, rc_d),
            meal_stat_card("Total Half-Paid", half_paid["total"], hp_b, hp_l, hp_d),
            meal_stat_card("Total Not Paid",not_paid["total"], np_b, np_l, np_d),
            meal_stat_card("Total Free",free["total"], f_b, f_l, f_d)
        ]
    
    # Scrollable container to display all meal stats cards
    meal_stats_container = ft.Column(
        height=450,  # fixed height, adjust as needed
        scroll=ft.ScrollMode.AUTO,
        controls=generate_meal_statistics(page.current_emp_id)  # populate cards directly
    )

    # Right column
    right_column = ft.Column(
        spacing=15,
        width=250,
        controls=[
            employee_card,
            meal_stats_container
        ]
    )

    # Combine left + right columns at top
    content_area.content = ft.Row(
        spacing=40,
        controls=[left_column, right_column],
        vertical_alignment=ft.CrossAxisAlignment.START,
        expand=True
    )

    # Ensure container is added to the page
    if content_area not in page.controls:
        page.controls.append(content_area)

    content_area.update()



