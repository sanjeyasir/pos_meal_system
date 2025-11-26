import flet as ft
from datetime import date, timedelta

def meal_order_view(page: ft.Page, content_area: ft.Container):
    page.title = "🪴Hayleys Eco Solutions Meal Management System"

    employee = {"name": page.current_name, "role": page.current_designation, "empid":page.current_emp_id}

    # -----------------------------
    # STATE
    # -----------------------------
    selected_meal_type = None
    breakfast_count = ft.Text("0", size=20, weight="bold")
    lunch_count = ft.Text("0", size=20, weight="bold")
    dinner_count = ft.Text("0", size=20, weight="bold")

    # Order readiness flag
    order_ready = False

    # Container that will hold the chronological meal cards
    meals_visual_container = ft.Column(spacing=8)

    # Error message text
    error_text = ft.Text("", size=14, color=ft.Colors.RED)

    # -----------------------------
    # DATE SELECTORS (Year, Month, Day)
    # -----------------------------
    today = date.today()
    years = [str(y) for y in range(today.year - 5, today.year + 6)]
    months = [str(m).zfill(2) for m in range(1, 13)]
    days = [str(d).zfill(2) for d in range(1, 32)]

    def create_date_dropdowns():
        year = ft.Dropdown(label="Year", width=100, options=[ft.dropdown.Option(y) for y in years], value=str(today.year))
        month = ft.Dropdown(label="Month", width=80, options=[ft.dropdown.Option(m) for m in months], value=str(today.month).zfill(2))
        day = ft.Dropdown(label="Day", width=80, options=[ft.dropdown.Option(d) for d in days], value=str(today.day).zfill(2))
        day_of_week = ft.Text(today.strftime("%A"), size=14)

        def update_day(e):
            try:
                y, m, d = int(year.value), int(month.value), int(day.value)
                dt = date(y, m, d)
                day_of_week.value = dt.strftime("%A")
                page.update()
            except Exception:
                # invalid date (e.g. Feb 30) - ignore
                day_of_week.value = ""
                page.update()

        year.on_change = update_day
        month.on_change = update_day
        day.on_change = update_day

        return ft.Row(spacing=10, controls=[year, month, day, day_of_week])

    from_date_row = create_date_dropdowns()
    to_date_row = create_date_dropdowns()

    # -----------------------------
    # MEAL BUTTONS + HIGHLIGHT
    # -----------------------------
    def highlight_button(btn: ft.ElevatedButton):
        nonlocal selected_meal_type
        for b in [breakfast_btn, lunch_btn, dinner_btn]:
            b.style = ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=16),
                                     side=ft.BorderSide(width=0, color="transparent"))
        btn.style = ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=16),
                                   side=ft.BorderSide(width=8, color=ft.Colors.AMBER_300))
        selected_meal_type = btn.data
        page.update()

    breakfast_btn = ft.ElevatedButton(
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
            controls=[
                ft.Icon(ft.Icons.RESTAURANT_MENU, size=44, color=ft.Colors.WHITE),
                ft.Text("Breakfast\nඋදෑසන ආහාරය\nகாலை உணவு", size=18, text_align=ft.TextAlign.CENTER,color=ft.Colors.WHITE)
            ]
        ),
        width=280,
        height=200,
        bgcolor=ft.Colors.AMBER_700,
        data="breakfast",
        on_click=lambda e: highlight_button(breakfast_btn),
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=16))
    )

    lunch_btn = ft.ElevatedButton(
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
            controls=[
                ft.Icon(ft.Icons.RESTAURANT_MENU, size=44, color=ft.Colors.WHITE),
                ft.Text("Lunch\nදිවා ආහාරය\nமதிய உணவு", size=18, text_align=ft.TextAlign.CENTER,color=ft.Colors.WHITE)
            ]
        ),
        width=280,
        height=200,
        bgcolor=ft.Colors.BLUE_700,
        data="lunch",
        on_click=lambda e: highlight_button(lunch_btn),
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=16))
    )

    dinner_btn = ft.ElevatedButton(
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
            controls=[
                ft.Icon(ft.Icons.RESTAURANT_MENU, size=44, color=ft.Colors.WHITE),
                ft.Text("Dinner\nරාත්රී ආහාරය\nஇரவு உணவு", size=18, text_align=ft.TextAlign.CENTER,color=ft.Colors.WHITE)
            ]
        ),
        width=280,
        height=200,
        bgcolor=ft.Colors.GREEN_700,
        data="dinner",
        on_click=lambda e: highlight_button(dinner_btn),
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=16))
    )

    # -----------------------------
    # COUNTERS (max 1)
    # -----------------------------
    def increment(counter, meal_type):
        if selected_meal_type != meal_type:
            # quick feedback: show a small snackbar
            page.snack_bar = ft.SnackBar(ft.Text("Select the meal before incrementing"), bgcolor=ft.Colors.AMBER_700, duration=1000)
            page.snack_bar.open = True
            page.update()
            return
        if int(counter.value) >= 1:
            return  # max 1 per meal
        counter.value = str(int(counter.value) + 1)
        page.update()

    def decrement(counter, meal_type):
        if selected_meal_type != meal_type:
            page.snack_bar = ft.SnackBar(ft.Text("Select the meal before changing count"), bgcolor=ft.Colors.AMBER_700, duration=1000)
            page.snack_bar.open = True
            page.update()
            return
        if int(counter.value) > 0:
            counter.value = str(int(counter.value) - 1)
            page.update()

    def build_counter(label, counter_obj, meal_type):
        return ft.Column(
            spacing=6,
            horizontal_alignment="center",
            controls=[
                ft.Text(label, size=14, weight="bold"),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=16,
                    controls=[
                        ft.IconButton(icon=ft.Icons.REMOVE, on_click=lambda e: decrement(counter_obj, meal_type)),
                        counter_obj,
                        ft.IconButton(icon=ft.Icons.ADD, on_click=lambda e: increment(counter_obj, meal_type)),
                    ]
                )
            ]
        )

    # -----------------------------
    # Set Order & Confirm
    # -----------------------------
    def parse_date_from_row(row):
        # row.controls: [year, month, day, day_of_week]
        y = int(row.controls[0].value)
        m = int(row.controls[1].value)
        d = int(row.controls[2].value)
        return date(y, m, d)

    def set_order(e):
        nonlocal order_ready
        error_text.value = ""
        meals_visual_container.controls.clear()

        # Parse dates
        try:
            start = parse_date_from_row(from_date_row)
            end = parse_date_from_row(to_date_row)
        except Exception:
            error_text.value = "Invalid date selected."
            order_ready = False
            page.update()
            return

        # Validate range
        if start > end:
            error_text.value = "Invalid date range selected!"
            order_ready = False
            page.update()
            return

        # Get counts
        b_cnt = int(breakfast_count.value)
        l_cnt = int(lunch_count.value)
        d_cnt = int(dinner_count.value)

        if (b_cnt + l_cnt + d_cnt) == 0:
            error_text.value = "No meals selected. Set breakfast/lunch/dinner counts first."
            order_ready = False
            page.update()
            return

        # Build chronological list:
        # iterate from start to end inclusive, for each day add cards in order: Breakfast, Lunch, Dinner
        current = start
        while current <= end:
            # For each meal type, if count>0 append that many cards (count is 0 or 1 in your design)
            if b_cnt > 0:
                meals_visual_container.controls.append(
                    ft.Card(
                        content=ft.Container(
                            padding=8,
                            width=260,
                            content=ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Row(controls=[ft.Icon(ft.Icons.FREE_BREAKFAST, size=18, color=ft.Colors.GREEN_700),
                                                     ft.Text("Breakfast", size=14, weight="bold")]),
                                    ft.Column(controls=[ft.Text(current.strftime("%Y-%m-%d"), size=12),
                                                        ft.Text(current.strftime("%A"), size=11, color=ft.Colors.BLACK54)])
                                ]
                            )
                        ),
                        elevation=1
                    )
                )
            if l_cnt > 0:
                meals_visual_container.controls.append(
                    ft.Card(
                        content=ft.Container(
                            padding=8,
                            width=260,
                            content=ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Row(controls=[ft.Icon(ft.Icons.SET_MEAL, size=18, color=ft.Colors.BLUE_700),
                                                     ft.Text("Lunch", size=14, weight="bold")]),
                                    ft.Column(controls=[ft.Text(current.strftime("%Y-%m-%d"), size=12),
                                                        ft.Text(current.strftime("%A"), size=11, color=ft.Colors.BLACK54)])
                                ]
                            )
                        ),
                        elevation=1
                    )
                )
            if d_cnt > 0:
                meals_visual_container.controls.append(
                    ft.Card(
                        content=ft.Container(
                            padding=8,
                            width=260,
                            content=ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Row(controls=[ft.Icon(ft.Icons.NIGHTLIGHT_ROUND, size=18, color=ft.Colors.ORANGE_700),
                                                     ft.Text("Dinner", size=14, weight="bold")]),
                                    ft.Column(controls=[ft.Text(current.strftime("%Y-%m-%d"), size=12),
                                                        ft.Text(current.strftime("%A"), size=11, color=ft.Colors.BLACK54)])
                                ]
                            )
                        ),
                        elevation=1
                    )
                )
            current = current + timedelta(days=1)

        # If we got here, order is prepared
        order_ready = True
        error_text.value = ""
        page.update()

    def confirm_order(e):
        # only allow if set_order ran successfully
        # if not order_ready:
        #     page.snack_bar = ft.SnackBar(ft.Text("Please Set Order before Confirming."), bgcolor=ft.Colors.AMBER_700, duration=1200)
        #     page.snack_bar.open = True
        #     page.update()
        #     return

        # gather summary (you can replace with saving to DB, etc.)
        start = parse_date_from_row(from_date_row)
        end = parse_date_from_row(to_date_row)
        b_cnt = int(breakfast_count.value); l_cnt = int(lunch_count.value); d_cnt = int(dinner_count.value)
        total_days = (end - start).days + 1
        summary = f"Confirmed: {total_days} day(s)\nBreakfast/day: {b_cnt}\nLunch/day: {l_cnt}\nDinner/day: {d_cnt}"
        
        # employee = {"name": page.current_name, "role": page.current_designation, "empid":page.current_emp_id}

        parse_employee_id= page.current_emp_id
        parse_employee_name=page.current_name
        parse_current_designation= page.current_designation

        reqBody={
            "emp_id":parse_employee_id,
            "emp_name":parse_employee_name,
            "current_designation":parse_current_designation,
            "start_date":start,
            "end_date":end,
            "breakfast":b_cnt,
            "lunch":l_cnt,
            "dinner":d_cnt,
            "total_days":total_days
        }

        page.reqBody=reqBody

        from ui.meal_confirm_view_order import meal_confirm_view_order
        meal_confirm_view_order(page, content_area)

        # # feedback to user
        # page.snack_bar = ft.SnackBar(ft.Text("Order confirmed."), bgcolor=ft.Colors.GREEN_700, duration=1400)
        # page.snack_bar.open = True
        # page.update()

    # -----------------------------
    # Back function (preserve your existing pattern)
    # -----------------------------
    def go_back(e):
        from ui.meal_create_view import meal_create_view
        meal_create_view(page, content_area)

    # Buttons: Set Order and Confirm side-by-side
    set_btn = ft.ElevatedButton("Set Order", width=140, on_click=set_order, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)))
    confirm_btn = ft.ElevatedButton("Confirm Order", width=160, on_click=confirm_order, bgcolor=ft.Colors.GREEN_700, color=ft.Colors.WHITE,
                                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)))
    # Initially confirm should be clickable but will be prevented by order_ready check; if you prefer disabled UI:
    # confirm_btn.disabled = True

    # -----------------------------
    # LEFT and RIGHT COLUMNS + layout (visual container below counters)
    # -----------------------------
    left_column = ft.Column(
        spacing=18,
        expand=True,
        horizontal_alignment="center",
        controls=[
            # Back button row
            ft.Row(spacing=8, controls=[
                ft.ElevatedButton("← Back", width=100, height=50,  on_click=go_back, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)))
            ]),
            # Meal buttons
            ft.Row(spacing=32, alignment=ft.MainAxisAlignment.CENTER, controls=[breakfast_btn, lunch_btn, dinner_btn]),
            # Counters
            ft.Row(spacing=32, alignment=ft.MainAxisAlignment.CENTER, controls=[
                build_counter("Breakfast", breakfast_count, "breakfast"),
                build_counter("Lunch", lunch_count, "lunch"),
                build_counter("Dinner", dinner_count, "dinner")
            ]),
            # Dates in one row
            ft.Row(spacing=20, alignment=ft.MainAxisAlignment.CENTER, controls=[from_date_row, to_date_row]),
            # Set + Confirm + Error text on same horizontal grouping
            ft.Row(spacing=16, alignment=ft.MainAxisAlignment.CENTER, controls=[set_btn, confirm_btn, error_text]),
            # Visual chronological meal cards (scrollable box)    
        ]
    )

    # Right column small employee card (unchanged)
    right_column = ft.Column(
        spacing=20,
        width=300,
        controls=[
            ft.Card(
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
            ),
            ft.Text("Ordered Meals", size=16, weight="bold"),
            ft.Container(
                content=ft.Column(
                    controls=[
                        meals_visual_container
                    ],
                    scroll=ft.ScrollMode.AUTO,   # <-- scrolling applied here
                ),
                height=450,
                width=680,
                padding=10,
                border_radius=8,
            )
        ]
    )
    # -----------------------------
    content_area.content = ft.Row(
        spacing=40,
        expand=True,
        controls=[left_column, right_column]
    )
    content_area.update()



