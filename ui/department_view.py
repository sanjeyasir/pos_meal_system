import flet as ft
from controllers.department_controller import DepartmentController

def department_view(page, content_area):
    controller = DepartmentController()
    content_area.controls.clear()

    dept_id = ft.TextField(label="Dept ID")
    name = ft.TextField(label="Name")

    dept_table = ft.DataTable(columns=[
        ft.DataColumn(ft.Text("ID")),
        ft.DataColumn(ft.Text("Dept ID")),
        ft.DataColumn(ft.Text("Name")),
        ft.DataColumn(ft.Text("Action"))
    ], rows=[])

    def refresh_departments():
        dept_table.rows.clear()
        for d in controller.get_departments():
            dept_table.rows.append(ft.DataRow(cells=[
                ft.DataCell(ft.Text(str(d[0]))),
                ft.DataCell(ft.Text(d[1])),
                ft.DataCell(ft.Text(d[2])),
                ft.DataCell(ft.IconButton(icon=ft.Icons.DELETE, on_click=lambda e, did=d[0]: delete_department(did)))
            ]))
        page.update()

    def add_department(e):
        controller.add_department(dept_id.value, name.value)
        refresh_departments()

    def delete_department(did):
        controller.delete_department(did)
        refresh_departments()

    content_area.controls.extend([dept_id, name,
                                  ft.ElevatedButton(text="Add Department", on_click=add_department),
                                  dept_table])
    refresh_departments()