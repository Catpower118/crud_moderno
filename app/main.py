import flet as ft
from view.interfaz import Interfaz

def main(page: ft.Page):
    page.title = "CRUD de productos"
    page.bgcolor = "#0F172A"
    page.window.icon = "inventario.ico"
    page.theme = ft.Theme(
        color_scheme=ft.ColorScheme(
            primary="#6366F1",
            on_primary="#FFFFFF",
            secondary="#06B6D4",
            on_secondary="#FFFFFF",
            surface="#1E293B",
            on_surface="#E2E8F0",
            error="#EF4444",
            on_error="#FFFFFF",
        )
    )
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0

    mostrar = Interfaz(page)

    page.add(
        ft.Row(
            controls=[
                mostrar.titulo()
            ]
        ),
        ft.Row(
            controls=[
                mostrar.sidebar(),
                mostrar.contenedor_principal
            ],
            expand=True
        )
    )

if __name__ == "__main__":
    ft.run(main, assets_dir="assets")
