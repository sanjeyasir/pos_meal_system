import flet as ft
from ui.dashboard_view import dashboard_view
from ui.meal_order_view import meal_order_view
from controllers.meal_controller import MealController
from controllers.user_controller import UserController
import asyncio

def meal_confirm_view_order(page: ft.Page, content_area: ft.Container):
    order_details = page.reqBody
    mealcontroller = MealController()
    usercontroller = UserController()

    page.title = "Confirm Order"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.bgcolor = ft.Colors.BLUE_GREY_50

    # ----------------- MESSAGE CONTAINER (SUCCESS / ERROR) -----------------
    message_list = ft.ListView(
        controls=[],
        spacing=5,
        padding=0,
        auto_scroll=True,
    )

    # Wrap ListView in Container for background, border radius, and scroll
    log_container = ft.Container(
        content=message_list,
    )

    def go_back(e):
        from ui.meal_create_view import meal_create_view
        meal_create_view(page, content_area)
    
    

    def confirm_creation_order(e):
        outcome = usercontroller.get_usercategoryinfo(page.category_name)
        check_category= outcome.get("message")
        details= outcome.get("outcome")

        if check_category == True:

            results = mealcontroller.create_meal_order(details[2],order_details, created_by=order_details['emp_name'])
            
            print(results)
            
            if not results:
                return

            message_list.controls.clear()

            print(results)

            # Loop through combined success/error items
            for item in results:
                if item.get("type") == "success":
                    emoji = "✅"
                    message_text = f"{emoji} - {item.get('message')} ආහාර සාර්ථකව නිර්මාණය කරන ලදි \nஉணவு வெற்றிகரமாக உருவாக்கப்பட்டது"
                    color = ft.Colors.GREEN_700
                else:
                    emoji = "❌"
                    message_text = f"{emoji} - {item.get('message')} ආහාර දැනටමත් ඇත \nஉணவு ஏற்கனவே உருவாக்கப்பட்டிருக்கிறது"
                    color = ft.Colors.RED_700

                message_list.controls.append(
                    ft.Text(message_text, size=14, color=color)
                )

            page.update()

        else:
            emoji = "❌"
            message_text = (
                f"{emoji} - Category details not found | වර්ගීකරණ විස්තර හමු නොවිනි | "
                f"வகைப்பாடு தொடர்பான விவரங்கள் கிடைக்கவில்லை\n"
                f"Contact HR to update user information | "
                f"පරිශීලක තොරතුරු යාවත්කාලීන කිරීමට HR අමතන්න | "
                f"பயனர் தகவலை புதுப்பிக்க HR-ஐ தொடர்பு கொள்ளவும்"
            )
            color = ft.Colors.RED_700
            message_list.controls.append(
                ft.Text(message_text, size=14, color=color)
            )
            page.update()


        

    # ------------------ DISPLAY ORDER DETAILS ------------------
    detail_items = [
        f"Employee ID: {order_details['emp_id']}",
        f"Employee Name: {order_details['emp_name']}",
        f"Designation: {order_details['current_designation']}",
        f"Start Date: {order_details['start_date']}",
        f"End Date: {order_details['end_date']}",
        f"Total Days: {order_details['total_days']}",
        f"Breakfast Count: {order_details['breakfast']}",
        f"Lunch Count: {order_details['lunch']}",
        f"Dinner Count: {order_details['dinner']}",
    ]

    detail_column = ft.Column(
        controls=[ft.Text(line, size=16) for line in detail_items],
        spacing=8,
        horizontal_alignment=ft.CrossAxisAlignment.START
    )

    # ------------------ LEFT / RIGHT LAYOUT ------------------
    main_row = ft.Row(
        spacing=20,
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            # Left: Order details card
            ft.Card(
                elevation=12,
                shape=ft.RoundedRectangleBorder(radius=16),
                content=ft.Container(
                    width=460,
                    padding=20,
                    bgcolor=ft.Colors.WHITE,
                    border_radius=16,
                    content=ft.Column(
                        spacing=20,
                        controls=[
                            ft.Text("Confirm Meal Order", size=22, weight="bold"),
                            ft.Divider(),
                            detail_column,
                            ft.Divider(),
                            ft.Row(
                                spacing=20,
                                alignment=ft.MainAxisAlignment.CENTER,
                                controls=[
                                    ft.ElevatedButton(
                                        "Yes, Create Order",
                                        bgcolor=ft.Colors.GREEN_700,
                                        color=ft.Colors.WHITE,
                                        on_click=confirm_creation_order
                                    ),
                                    ft.ElevatedButton(
                                        "Return to main screen",
                                        bgcolor=ft.Colors.GREY_400,
                                        color=ft.Colors.WHITE,
                                        on_click=go_back
                                    ),
                                ]
                            ),
                        ]
                    )
                )
            ),
            # Right: Scrollable log container
            log_container
        ]
    )

    # ------------------ ATTACH PAGE CONTENT ------------------
    content_area.content = ft.Container(
        content=main_row,
        alignment=ft.alignment.center,
        expand=True
    )

    page.controls.clear()
    page.add(content_area)
    page.update()





