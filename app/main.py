import flet as ft   
from view.interfaz import Interfaz

def main(page: ft.Page):
    page.title = "CRUD de productos"
    page.badgecolor = "#24E0EA"
    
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
    ft.run(main)