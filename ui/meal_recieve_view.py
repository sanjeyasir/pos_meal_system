import flet as ft
from datetime import datetime, date
from controllers.meal_controller import MealController
from datetime import date as dt_date, timedelta
from datetime import datetime



def meal_recieve_view(page: ft.Page, content_area: ft.Container):
    page.title = "🪴Hayleys Eco Solutions Meal Management System"
    current_dt = datetime.now().strftime("%Y-%m-%d  %I:%M %p")  # Example: 2025-11-24  09:55 AM

    controller = MealController()

    employee = {"name": page.current_name, "role": page.current_designation, "empid": page.current_emp_id}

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

    # -----------------------------
    # STATE
    # -----------------------------
    selected_meal = ft.Ref[ft.ElevatedButton]()  # Reference to selected meal button

    # Status card
    status_card = ft.Card(
        elevation=4,
        content=ft.Container(
            padding=16,
            width=400,
            height=80,
            border_radius=12,
            bgcolor=ft.Colors.YELLOW_100,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=12,
                controls=[
                    ft.Text("ℹ️", size=28),
                    ft.Text("Please select a meal", size=16, weight=ft.FontWeight.BOLD)
                ]
            )
        )
    )

    # Function to update status
    def update_status(message: str, status_type="info"):
        emoji = "ℹ️"
        bgcolor = ft.Colors.YELLOW_100
        if status_type == "error":
            emoji = "❌"
            bgcolor = ft.Colors.RED_100
        elif status_type == "success":
            emoji = "✅"
            bgcolor = ft.Colors.GREEN_100

        status_card.content.bgcolor = bgcolor
        status_card.content.content.controls[0].value = emoji
        status_card.content.content.controls[1].value = message
        status_card.content.update()

    # -----------------------------
    # TIME RANGES
    # -----------------------------
    meal_times = {
        "Breakfast": (6, 11),
        "Lunch": (11, 15),
        "Dinner": (15, 21)
    }

    # -----------------------------
    # PAYLOAD
    # -----------------------------
    # employee_meal_date = {
    #     "category_type": "Half-paid",
    #     "date": "2025-11-19",
    #     "meals_ordered": [
    #         {
    #             "Breakfast": "Recieved",
    #             "Lunch": "ordered",
    #             "Dinner": "ordered",
    #         }
    #     ]
    # }
    
    date = dt_date.today()
    if hasattr(date, "strftime"):
        date = date.strftime("%Y-%m-%d")


    employee_meal_date =  controller.get_all_meal_allocations_for_recieved(page.current_emp_id,date)

    print("=====>employee meal data")
    print(employee_meal_date)
   
    now_hh = datetime.now().hour

    def create_meal_button(meal_name):
        data = employee_meal_date  # already a dict
        

        # to any future developer reading this, the system only will create a meal for the user
        # if the user had created for a meal type already delete that entry create the appropriate record
        # from powerapps at least 30 mins it is been reflected on the system
        meal_status_counts = data["meals_ordered"][0].get(meal_name, {})
        pay_category = data["category_type"]

        # Determine status based on counts
        if meal_status_counts.get("Recieved", 0) > 0:
            status = "recieved"
        elif meal_status_counts.get("Ordered", 0) > 0:
            status = "ordered"
        else:
            status = "-"

        start_hh, end_hh = meal_times[meal_name]
        now_hh = datetime.now().hour

        if status == "recieved":
            enabled = False
            bgcolor = ft.Colors.GREEN_700
        else:
            enabled = (status == "ordered") and (start_hh <= now_hh < end_hh)
            bgcolor = ft.Colors.AMBER_700 if enabled else ft.Colors.GREY

        btn = ft.ElevatedButton(
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=6,
                controls=[
                    ft.Icon(ft.Icons.RESTAURANT_MENU, size=36, color=ft.Colors.WHITE),
                    ft.Text(
                        f"{meal_name}\n{meal_name} ආහාරය\n{meal_name} உணவு\n({pay_category})\nStatus: {status}",
                        size=18,
                        text_align=ft.TextAlign.CENTER,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE
                    )
                ]
            ),
            width=220,
            height=180,
            bgcolor=bgcolor,
            disabled=not enabled,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=16))
        )

        # Highlight selection and print record details
        def on_click(e):
            if selected_meal.current:
                selected_meal.current.bgcolor = ft.Colors.AMBER_700
                selected_meal.current.update()
            selected_meal.current = btn
            btn.bgcolor = ft.Colors.BLUE_700
            btn.update()
            update_status(f"Selected meal: {meal_name}", status_type="info")

            # Print the meal record details
            print(f"=== Meal details for {meal_name} ===")
            print(f"Employee: {page.current_name} ({page.current_emp_id})")
            print(f"Pay Category: {pay_category}")
            print(f"Status counts: {meal_status_counts}")

        if enabled:
            btn.on_click = on_click

        return btn

    # -----------------------------
    # Create meal buttons
    # -----------------------------
    breakfast_btn = create_meal_button("Breakfast")
    lunch_btn = create_meal_button("Lunch")
    dinner_btn = create_meal_button("Dinner")

    # -----------------------------
    # Confirm button
    # -----------------------------
    def confirm_action(e):
        controller = MealController()
        if not selected_meal.current:
            update_status("Please select a meal first!", status_type="error")
        else:
            meal_name = selected_meal.current.content.controls[1].value.splitlines()[0]
            update_status(f"{meal_name} confirmed!", status_type="success")  
            meal_status_counts = employee_meal_date["meals_ordered"][0].get(meal_name, {})          
            allocation_id=meal_status_counts.get("Id")
            status="Recieved"
            result= controller.update_meal_allocation_status(allocation_id, status)


            # Optionally, update payload to 'Recieved'
            selected_meal.current.bgcolor = ft.Colors.GREEN_700
            selected_meal.current.disabled = True
            selected_meal.current.update()
            selected_meal.current = None

    confirm_btn = ft.ElevatedButton(
        "Confirm",
        width=240,
        height=60,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=16)),
        on_click=confirm_action
    )

    # -----------------------------
    # Back function
    # -----------------------------
    def go_back(e):
        from ui.meal_create_view import meal_create_view
        meal_create_view(page, content_area)

    # -----------------------------
    # LEFT COLUMN
    # -----------------------------

    left_column = ft.Column(
        spacing=20,
        expand=True,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Row(
                spacing=16,
                controls=[
                    ft.ElevatedButton("← Back", width=100, height=50, on_click=go_back,
                                      style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)))
                ]
            ),
            
            ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        f"📅 {current_dt}\nBreakfast (6–9 AM), Lunch (11–1 PM), Dinner (4–9 PM)\nඋදේ (6–9), මධ්‍යහන (11–1), රාත්‍රී (4–9)\nகாலை (6–9), மதியம் (11–1), இரவு (4–9)",
                        size=20,
                        text_align=ft.TextAlign.CENTER,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.RED_700
                    )
                ]
            ),

            ft.Row(
                spacing=20,
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[breakfast_btn, lunch_btn, dinner_btn]
            ),
            confirm_btn,
            status_card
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
        free  = controller.get_all_meal_allocations_status(emp_id, None, "Free", None)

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


    
    content_area.content = ft.Row(
        spacing=40,
        expand=True,
        controls=[left_column, right_column]
    )
    content_area.update()


