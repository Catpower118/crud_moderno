import flet as ft     

class Interfaz:
    def __init__(self, page: ft.Page):
        self.page = page 
        self.contenedor_principal = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text("Bienvenido al CRUD", size=30, color="white"),
                    ft.Text("""
                            Este es un sistema CRUD de productos desarrollado con flet y python
                            permite crear, leer, actualizar y eliminar productos de una base de datos.
                            todos los cambios se guardan en la base de datos y se reflejan en la interfaz de usuario.
                            Este programa fue desarrollado por:
                            - Francisco zaid 
                            estudiante de la carrera de ingenieria en sistemas computacionales
                            """, size=20, color="white")
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER
            ),
            expand=True,
            bgcolor="black",
            padding=10,
            border_radius=10,
            alignment=ft.Alignment.CENTER     
        )
        
    def sidebar(self):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.TextButton("Inicio", icon=ft.Icons.DASHBOARD, style=ft.ButtonStyle(color="white")),
                    ft.TextButton("Crear", icon=ft.Icons.SHOPPING_CART, style=ft.ButtonStyle(color="white")),
                    ft.TextButton("Ver productos", icon=ft.Icons.VIEW_LIST, style=ft.ButtonStyle(color="white")),
                    ft.TextButton("Actualizar", icon=ft.Icons.UPDATE, style=ft.ButtonStyle(color="white")),
                    ft.TextButton("Eliminar", icon=ft.Icons.DELETE, style=ft.ButtonStyle(color="white"))
                    
                ],
                spacing=10
            ),
            width=200,
            bgcolor="blue",
            padding=10,
            border_radius=10
        )
    
    def titulo(self):
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Text("CRUD de productos", size=30, color="white"),
                    ft.Icon(ft.Icons.PEOPLE, color="white", size=30)
                ]
            ),
            alignment=ft.Alignment.CENTER,
            padding=10,
            height=75,
            bgcolor="blue",
            border_radius=10,
            width=1250
        )