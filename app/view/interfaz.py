import flet as ft     
from components.logica import Logica

class Interfaz:
    def __init__(self, page: ft.Page):
        self.page = page 
        self.logica = Logica()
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
        # Campos de entrada para la base de datos
        self.entrada_sesion = ft.TextField(label="Usuario", width=200, height=50, border_color="blue",
                                           border_radius=10, text_size=20, color="white", bgcolor="black")
        self.entrada_localhost = ft.TextField(label="Localhost", width=200, height=50, border_color="blue",
                                             border_radius=10, text_size=20, color="white", bgcolor="black")
        self.entrada_contrasena = ft.TextField(label="Contraseña", width=200, height=50, border_color="blue",
                                              border_radius=10, text_size=20, color="white", bgcolor="black", password=True)
        self.entrada_database = ft.TextField(label="Base de datos", width=200, height=50, border_color="blue",
                                             border_radius=10, text_size=20, color="white", bgcolor="black")
        
        # campos para la opcion crear 
        self.texto_nombre = ft.Text("Nombre del producto", size=20, color="white")
        self.texto_descripcion = ft.Text("Descripcion del producto", size=20, color="white")
        self.texto_cantidad = ft.Text("Cantidad del producto", size=20, color="white")
        self.texto_precio = ft.Text("Precio del producto", size=20, color="white")
        
        self.entrada_nombre = ft.TextField(label="Nombre", width=200, height=50, border_color="blue",
                                          border_radius=10, text_size=20, color="white", bgcolor="black")
        self.entrada_descripcion = ft.TextField(label="Descripcion", width=200, height=50, border_color="blue",
                                               border_radius=10, text_size=20, color="white", bgcolor="black")
        self.entrada_cantidad = ft.TextField(label="Cantidad", width=200, height=50, border_color="blue",
                                            border_radius=10, text_size=20, color="white", bgcolor="black")
        self.entrada_precio = ft.TextField(label="Precio", width=200, height=50, border_color="blue",
                                         border_radius=10, text_size=20, color="white", bgcolor="black")
        
        # campo para la opcion buscar
        self.buscar_id = ft.TextField(label="ID del producto", width=200, height=50, border_color="blue",
                                     border_radius=10, text_size=20, color="white", bgcolor="black")
        
        # campo para la opcion actualizar
        self.actualizar_id = ft.TextField(label="ID del producto", width=200, height=50, border_color="blue",
                                         border_radius=10, text_size=20, color="white", bgcolor="black")
        self.actualizar_cantidad = ft.TextField(label="Cantidad", width=200, height=50, border_color="blue",
                                              border_radius=10, text_size=20, color="white", bgcolor="black")
        self.actualizar_precio = ft.TextField(label="Precio", width=200, height=50, border_color="blue",
                                           border_radius=10, text_size=20, color="white", bgcolor="black")
        
        # campo para la opcion eliminar
        self.eliminar_id = ft.TextField(label="ID del producto", width=200, height=50, border_color="blue",
                                      border_radius=10, text_size=20, color="white", bgcolor="black")
        
    def mensaje_error(self, mensaje):
        alerta = ft.AlertDialog(
            title=ft.Text("Error", size=20, color="red"),
            content=ft.Text(mensaje, size=20, color="red"),
            actions=[
                ft.TextButton("Cerrar", on_click=lambda e: self.page.pop_dialog())
            ]
        )
        self.page.show_dialog(alerta)
    
    def mensaje_exito(self, mensaje):
        alerta = ft.AlertDialog(
            title=ft.Text("Exito", size=20, color="green"),
            content=ft.Text(mensaje, size=20, color="green"),
            actions=[
                ft.TextButton("Cerrar", on_click=lambda e: self.page.pop_dialog())
            ]
        )
        self.page.show_dialog(alerta)
        
    def sidebar(self):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.TextButton("Inicio", icon=ft.Icons.DASHBOARD, style=ft.ButtonStyle(color="white"),
                                  on_click=self.vista_login),
                    ft.TextButton("Crear", icon=ft.Icons.SHOPPING_CART, style=ft.ButtonStyle(color="white"),
                                  on_click=self.vista_crear),
                    ft.TextButton("Ver productos", icon=ft.Icons.VIEW_LIST, style=ft.ButtonStyle(color="white"),
                                  on_click=self.buscar_producto),
                    ft.TextButton("Actualizar", icon=ft.Icons.UPDATE, style=ft.ButtonStyle(color="white"),
                                  on_click=self.vista_actualizar),
                    ft.TextButton("Eliminar", icon=ft.Icons.DELETE, style=ft.ButtonStyle(color="white"),
                                  on_click=self.vista_eliminar)
                    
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
            expand=True
        )
        
    def vista_login(self, e):
        self.contenedor_principal.content = ft.Column(
            controls=[
                ft.Text("Iniciar sesión", size=30, color="white"),
                self.entrada_sesion,
                self.entrada_localhost,
                self.entrada_contrasena,
                self.entrada_database,
                ft.Button("Iniciar sesión", bgcolor="blue", color="white", on_click=self.sesion_vista)
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER
        )
        self.page.update()
        
    def vista_crear(self, e):
        self.contenedor_principal.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text("Crear producto", size=30, color="white"),
                        ft.Icon(ft.Icons.ADD, color="white", size=30)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        self.texto_nombre,
                        self.entrada_nombre
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        self.texto_descripcion,
                        self.entrada_descripcion
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        self.texto_cantidad,
                        self.entrada_cantidad
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        self.texto_precio,
                        self.entrada_precio
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        ft.Button("Crear producto", bgcolor="blue", color="white", on_click=self.guardar_producto_vista)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        ft.Button("Crear tabla", bgcolor="blue", color="white", on_click=self.crear_tabla_vista)
                    ]
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER
        )
    def tabla_buscar(self):
        self.tabla_productos = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("ID", size=20, color="white")),
                ft.DataColumn(ft.Text("Nombre", size=20, color="white")),
                ft.DataColumn(ft.Text("Descripcion", size=20, color="white")),
                ft.DataColumn(ft.Text("Cantidad", size=20, color="white")),
                ft.DataColumn(ft.Text("Precio", size=20, color="white"))
            ],
            rows=[]
        )
        self.cargar_productos_tabla()
        return ft.Container(
            content=ft.Column(
                controls=[
                    self.tabla_productos
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                scroll="auto"
            ),
            width=800,
            height=400,
            bgcolor="black",
            border_radius=10,
            padding=10,
            margin=10,
            alignment=ft.Alignment.CENTER
        )

    def cargar_productos_tabla(self):
        self.tabla_productos.rows.clear()
        exito, datos = self.logica.listar_productos()
        if not exito:
            return
        for fila in datos:
            self.tabla_productos.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(fila[0]), size=16, color="white")),
                        ft.DataCell(ft.Text(str(fila[1]), size=16, color="white")),
                        ft.DataCell(ft.Text(str(fila[2]), size=16, color="white")),
                        ft.DataCell(ft.Text(str(fila[3]), size=16, color="white")),
                        ft.DataCell(ft.Text(str(fila[4]), size=16, color="white"))
                    ]
                )
            )

    def buscar_producto(self, e):
        self.contenedor_principal.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text("Buscar producto", size=30, color="white"),
                        ft.Icon(ft.Icons.SEARCH, color="white", size=30)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        ft.Text("Ingrese el ID del producto.", size=20, color="white"),
                        self.buscar_id,
                        ft.Button("Buscar", bgcolor="blue", color="white", on_click=self.buscar_producto_vista)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        self.tabla_buscar()
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                )
                
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER
        )
        self.page.update()
        
    def vista_actualizar(self, e):
        self.contenedor_principal.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text("Actualizar producto", size=30, color="white"),
                        ft.Icon(ft.Icons.UPDATE, color="white", size=30)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        ft.Text("Ingrese el ID del producto.", size=20, color="white"),
                        self.actualizar_id
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        self.texto_cantidad,
                        self.actualizar_cantidad
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        self.texto_precio,
                        self.actualizar_precio
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        ft.Button("Actualizar producto", bgcolor="blue", color="white", on_click=self.actualizar_vista_prd)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER
        )
        self.page.update()
        
    def vista_eliminar(self, e):
        self.contenedor_principal.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text("Eliminar producto", size=30, color="white"),
                        ft.Icon(ft.Icons.DELETE, color="white", size=30)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        ft.Text("Ingrese el ID del producto.", size=20, color="white"),
                        self.eliminar_id,
                        ft.Button("Eliminar", bgcolor="blue", color="white", on_click=self.eliminar_vista)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER
        )
        self.page.update()
        
    def guardar_producto_vista(self, e):
        try:
            producto = self.entrada_nombre.value
            descripcion = self.entrada_descripcion.value
            cantidad = self.entrada_cantidad.value
            precio = self.entrada_precio.value
            exito, mensaje = self.logica.guardar_producto(producto, descripcion, cantidad, precio)

            if exito:
                self.mensaje_exito(mensaje)
            else:
                self.mensaje_error(mensaje)
        except Exception as e:
            self.mensaje_error(f"Error: {str(e)}")
        finally:
            self.entrada_nombre.value = ""
            self.entrada_descripcion.value = ""
            self.entrada_cantidad.value = ""
            self.entrada_precio.value = ""
            self.page.update()
            
    def buscar_producto_vista(self, e):
        try:
            producto_buscar = self.buscar_id.value
            exito, mensaje = self.logica.buscar_producto(producto_buscar)
            if exito:
                self.mensaje_exito(mensaje)
            else:
                self.mensaje_error(mensaje)
        except Exception as e:
            self.mensaje_error(f"Error: {str(e)}")
        finally:
            self.buscar_id.value = ""
            self.cargar_productos_tabla()
            self.page.update()

    def eliminar_vista(self, e):
        try:
            id_eliminar = self.eliminar_id.value
            exito, mensaje = self.logica.eliminar_producto(id_eliminar)
            if exito:
                self.mensaje_exito(mensaje)
            else:
                self.mensaje_error(mensaje)
        except Exception as e:
            self.mensaje_error(f"Error: {str(e)}")
        finally:
            self.eliminar_id.value = ""
            self.page.update()
            
    def sesion_vista(self, e):
        try:
            host = self.entrada_localhost.value
            usuario = self.entrada_sesion.value
            contrasena = self.entrada_contrasena.value
            database = self.entrada_database.value
            
            exito, mensaje = self.logica.sesion(host, usuario, contrasena, database)
            
            if exito:
                self.mensaje_exito(mensaje)
            else:
                self.mensaje_error(mensaje)
        except Exception as e:
            self.mensaje_error(f"Error: {str(e)}")
        finally:
            self.entrada_localhost.value = ""
            self.entrada_sesion.value = ""
            self.entrada_contrasena.value = ""
            self.entrada_database.value = ""
            self.page.update()
            
    def actualizar_vista_prd(self, e):
        try: 
            id_actualizar = self.actualizar_id.value
            cantidad_actualizar = self.actualizar_cantidad.value
            precio_actualizar = self.actualizar_precio.value
            
            exito, mensaje = self.logica.actualizar_producto(id_actualizar, cantidad_actualizar, precio_actualizar)
            if exito:
                self.mensaje_exito(mensaje)
            else:
                self.mensaje_error(mensaje)
        except Exception as e:
            self.mensaje_error(f"Error: {str(e)}")
        finally:
            self.actualizar_id.value = ""
            self.actualizar_cantidad.value = ""
            self.actualizar_precio.value = ""
            self.page.update()          
            
    def crear_tabla_vista(self, e):
        try:
            exito, mensaje = self.logica.crear_tabla_lg()
            if exito:
                self.mensaje_exito(mensaje)
            else:
                self.mensaje_error(mensaje)
        except Exception as e:
            self.mensaje_error(f"Error: {str(e)}") 