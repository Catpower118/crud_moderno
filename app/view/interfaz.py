import flet as ft     
from components.logica import Logica
import math
from utils.logger import Logging
import traceback

# Paleta de colores moderna (tema oscuro con acentos indigo/cyan)
COL = {
    "bg": "#0F172A",
    "surface": "#1E293B",
    "surface_alt": "#273449",
    "primary": "#6366F1",
    "primary_hover": "#818CF8",
    "accent": "#06B6D4",
    "success": "#22C55E",
    "danger": "#EF4444",
    "warning": "#F59E0B",
    "text": "#E2E8F0",
    "text_muted": "#94A3B8",
    "border": "#334155",
}

# campo hecho por IA
def campo(label, ancho=280, **kwargs):
    # creamos el TextField para los campos
    return ft.TextField(
        label=label,
        width=ancho,
        height=55,
        border_color=COL["primary"],
        border_radius=12,
        text_size=17,
        color=COL["text"],
        label_style=ft.TextStyle(color=COL["text_muted"], size=15),
        bgcolor=COL["surface_alt"],
        focused_border_color=COL["accent"],
        focused_bgcolor=COL["surface"],
        **kwargs,
    )

# Campo hecho por IA
def boton(texto, on_click, color=None, icon=None):
    """Crea un botón con estilo moderno uniforme."""
    c = color or COL["primary"]
    return ft.Button(
        texto,
        icon=icon,
        bgcolor=c,
        color="white",
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12),
            padding=ft.Padding(24, 14, 24, 14),
            overlay_color="#FFFFFF20",
            elevation=4,
        ),
        on_click=on_click,
    )

# creamos la clase Interfaz para la logica del programa
class Interfaz:
    def __init__(self, page: ft.Page):
        self.page = page 
        self.logica = Logica()
        # creamos el contenedor principal del programa
        self.contenedor_principal = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text("Bienvenido al CRUD", size=32, color=COL["text"], weight=ft.FontWeight.BOLD),
                    ft.Text(
                            """
                            Este es un sistema CRUD de productos desarrollado con flet y python
                            permite crear, leer, actualizar y eliminar productos de una base de datos.
                            todos los cambios se guardan en la base de datos y se reflejan en la interfaz de usuario.
                            Este programa fue desarrollado por:
                            - Francisco zaid 
                            estudiante de la carrera de ingenieria en sistemas computacionales
                            """, size=17, color=COL["text_muted"])
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=16,
            ),
            expand=True,
            bgcolor=COL["surface"],
            padding=30,
            border_radius=16,
            alignment=ft.Alignment.CENTER,
            border=ft.Border.all(1, COL["border"]),
            gradient=ft.SweepGradient(
                center=ft.Alignment.CENTER,
                start_angle=0.0,
                end_angle=math.pi * 2,
                stops=[0.0, 0.25, 0.50, 0.75, 1.0],
                colors=[
                    COL["surface"],
                    COL["bg"],
                    COL["bg"],
                    COL["bg"],
                    COL["surface"]
                ]
            ),     
        )
        # Campos de entrada para la base de datos
        self.entrada_sesion = campo("Usuario")
        self.entrada_localhost = campo("Localhost")
        self.entrada_contrasena = campo("Contraseña", password=True)
        self.entrada_database = campo("Base de datos")
        
        # campos para la opcion crear 
        self.texto_nombre = ft.Text("Nombre del producto", size=17, color=COL["text"])
        self.texto_descripcion = ft.Text("Descripcion del producto", size=17, color=COL["text"])
        self.texto_cantidad = ft.Text("Cantidad del producto", size=17, color=COL["text"])
        self.texto_precio = ft.Text("Precio del producto", size=17, color=COL["text"])
        
        self.entrada_nombre = campo("Nombre")
        self.entrada_descripcion = campo("Descripcion")
        self.entrada_cantidad = campo("Cantidad")
        self.entrada_precio = campo("Precio")
        
        # campo para la opcion buscar
        self.buscar_id = campo("ID del producto")
        
        # campo para la opcion actualizar
        self.actualizar_id = campo("ID del producto")
        self.texto_cantidad_actualizar = ft.Text("Cantidad a agregar", size=17, color=COL["text"])
        self.actualizar_cantidad = campo("Cantidad a agregar")
        self.actualizar_precio = campo("Precio")
        
        # campo para la opcion eliminar
        self.eliminar_id = campo("ID del producto")
        
        # campos para la salida del producto
        self.salida_id = campo("ID del producto")
        self.salida_cantidad = campo("Cantidad a retirar")
        self.salida_precio = campo("Precio")
        
    # creamos la funcion para los mensajes de error    
    def mensaje_error(self, mensaje):
        alerta = ft.AlertDialog(
            bgcolor=COL["surface"],
            title=ft.Text("Error", size=22, color=COL["danger"], weight=ft.FontWeight.BOLD),
            content=ft.Text(mensaje, size=17, color=COL["text"]),
            actions=[
                ft.TextButton("Cerrar", on_click=lambda e: self.page.pop_dialog(),
                              style=ft.ButtonStyle(color=COL["danger"]))
            ]
        )
        self.page.show_dialog(alerta)
    
    # creamos la funcion para los mensajes de exito
    def mensaje_exito(self, mensaje):
        alerta = ft.AlertDialog(
            bgcolor=COL["surface"],
            title=ft.Text("Exito", size=22, color=COL["success"], weight=ft.FontWeight.BOLD),
            content=ft.Text(mensaje, size=17, color=COL["text"]),
            actions=[
                ft.TextButton("Cerrar", on_click=lambda e: self.page.pop_dialog(),
                              style=ft.ButtonStyle(color=COL["success"]))
            ]
        )
        self.page.show_dialog(alerta)
        
    # creamos el sidebar para dividir el contenido del programa    
    def sidebar(self):
        estilo_item = lambda color: ft.ButtonStyle(
            color=color,
            bgcolor=COL["surface_alt"],
            shape=ft.RoundedRectangleBorder(radius=12),
            padding=ft.Padding(14, 12, 14, 12),
            overlay_color="#FFFFFF15",
        )
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.Icon(ft.Icons.INVENTORY_2, color=COL["accent"], size=28),
                                ft.Text("Menú", size=18, color=COL["text"], weight=ft.FontWeight.BOLD)
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                        padding=10,
                        margin=ft.Margin(bottom=10),
                    ),
                    ft.TextButton("Inicio", icon=ft.Icons.DASHBOARD, style=estilo_item(COL["text"]),
                                  on_click=self.vista_login),
                    ft.TextButton("Crear", icon=ft.Icons.SHOPPING_CART, style=estilo_item(COL["text"]),
                                  on_click=self.tabs_crear),
                    ft.TextButton("Ver productos", icon=ft.Icons.VIEW_LIST, style=estilo_item(COL["text"]),
                                  on_click=self.tab_buscar_vista),
                    ft.TextButton("Actualizar", icon=ft.Icons.UPDATE, style=estilo_item(COL["text"]),
                                  on_click=self.pestana_division_actualizar),
                    ft.TextButton("Eliminar", icon=ft.Icons.DELETE, style=estilo_item(COL["danger"]),
                                  on_click=self.vista_eliminar)
                    
                ],
                spacing=8
            ),
            width=220,
            bgcolor=COL["bg"],
            padding=14,
            border_radius=16,
            border=ft.Border.all(1, COL["border"]),
        )
    
    # creamos el titulo del programa
    def titulo(self):
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Icon(ft.Icons.INVENTORY_2, color=COL["accent"], size=32),
                    ft.Text("CRUD de productos", size=28, color=COL["text"], weight=ft.FontWeight.BOLD),
                    ft.Icon(ft.Icons.PEOPLE, color=COL["primary"], size=30)
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12,
            ),
            alignment=ft.Alignment.CENTER,
            padding=14,
            height=75,
            bgcolor=COL["bg"],
            border_radius=16,
            expand=True,
            gradient=ft.LinearGradient(
                colors=[COL["bg"], COL["surface"], COL["bg"]],
                begin=ft.Alignment(-1, 0),
                end=ft.Alignment(1, 0),
            ),
        )
        
    # creamos la funcion de iniciar sesion     
    def vista_login(self, e):
        self.contenedor_principal.content = ft.Column(
            controls=[
                ft.Icon(ft.Icons.LOGIN, color=COL["accent"], size=44),
                ft.Text("Iniciar sesión", size=30, color=COL["text"], weight=ft.FontWeight.BOLD),
                self.entrada_sesion,
                self.entrada_localhost,
                self.entrada_contrasena,
                self.entrada_database,
                boton("Iniciar sesión", self.sesion_vista, color=COL["primary"], icon=ft.Icons.LOGIN)
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=16,
        )
        self.page.update()
    
    # creamos la funcion de crear productos
    def vista_crear(self):
        contenido = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Icon(ft.Icons.ADD, color=COL["accent"], size=34),
                        ft.Text("Crear producto", size=30, color=COL["text"], weight=ft.FontWeight.BOLD)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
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
                        boton("Crear producto", self.guardar_producto_vista, color=COL["success"], icon=ft.Icons.ADD)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=18,
        )
        return contenido
    
    # creamos la funcion de crear tablas de productos y movimientos
    def vista_crear_tablas(self):
        estilo_card = lambda: dict(
            width=450,
            height=300,
            border_radius=16,
            padding=24,
            alignment=ft.Alignment.CENTER,
            bgcolor=COL["surface"],
            border=ft.Border.all(1, COL["border"]),
        )
        contenido_1 = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Icon(ft.Icons.TABLE_CHART, color=COL["primary"], size=40),
                    ft.Text("CREAR TABLA PRODUCTOS", size=24, color=COL["text"], weight=ft.FontWeight.BOLD),
                    boton("Crear", self.crear_tabla_vista, color=COL["primary"], icon=ft.Icons.CREATE)
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=16,
            ),
            **estilo_card(),
        )
        contenido_2 = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Icon(ft.Icons.SWAP_VERT, color=COL["accent"], size=40),
                    ft.Text("CREAR TABLA MOVIMIENTOS", size=24, color=COL["text"], weight=ft.FontWeight.BOLD),
                    boton("Crear", self.crear_tabla_mov, color=COL["accent"], icon=ft.Icons.CREATE)
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=16,
            ),
            **estilo_card(),
        )
        return ft.Row(
            controls=[
                contenido_1,
                contenido_2
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=30,
        )
        
    # creamos la funcion de tabs para dividir el contenido
    def tabs_crear(self, e):
        self.contenedor_principal.content = ft.SafeArea(
            expand=True,
            content=ft.Tabs(
                selected_index=0,
                length=2,
                expand=True,
                content=ft.Column(
                    expand=True,
                    controls=[
                        ft.TabBar(
                            label_color=COL["accent"],
                            indicator_color=COL["accent"],
                            tabs=[
                                ft.Tab(label="Insertar productos", icon=ft.Icons.ADD),
                                ft.Tab(label="Crear tablas", icon=ft.Icons.CREATE)
                            ]
                        ),
                        ft.TabBarView(
                            expand=True,
                            controls=[
                                ft.Container(
                                    expand=True,
                                    alignment=ft.Alignment.CENTER,
                                    content=self.vista_crear()
                                ),
                                ft.Container(
                                    expand=True,
                                    alignment=ft.Alignment.CENTER,
                                    content=self.vista_crear_tablas()
                                )
                            ]
                        )
                    ]
                )
            )
        )    
        
        
    # creamos la funcion de tabla buscar
    def tabla_buscar(self):
        self.tabla_productos = ft.DataTable(
            heading_row_color=COL["primary"],
            heading_row_height=56,
            data_row_color=ft.Colors.with_opacity(0.0, COL["surface"]),
            border=ft.Border.all(1, COL["border"]),
            border_radius=12,
            columns=[
                ft.DataColumn(ft.Text("ID", size=17, color="white", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Nombre", size=17, color="white", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Descripcion", size=17, color="white", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Cantidad", size=17, color="white", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Precio", size=17, color="white", weight=ft.FontWeight.BOLD))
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
                scroll="auto",
                expand=True
            ),
            width=850,
            height=420,
            bgcolor=COL["surface"],
            border_radius=14,
            padding=16,
            margin=10,
            border=ft.Border.all(1, COL["border"]),
            alignment=ft.Alignment.CENTER
        )
    
    # creamos la funcion para refrescar la tabla de productos
    def cargar_productos_tabla(self):
        self.tabla_productos.rows.clear()
        exito, datos = self.logica.listar_productos()
        if not exito:
            return
        for fila in datos:
            self.tabla_productos.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(fila[0]), size=16, color=COL["primary"], weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(str(fila[1]), size=16, color=COL["text"])),
                        ft.DataCell(ft.Text(str(fila[2]), size=16, color=COL["text_muted"])),
                        ft.DataCell(ft.Text(str(fila[3]), size=16, color=COL["text"])),
                        ft.DataCell(ft.Text(str(fila[4]), size=16, color=COL["accent"], weight=ft.FontWeight.BOLD))
                    ]
                )
            )

    def cargar_movimientos_tabla(self):
        self.tabla_mov.rows.clear()
        exito, datos = self.logica.listar_movimientos()
        if not exito:
            return
        for fila in datos:
            color_tipo = COL["danger"] if str(fila[2]).upper() == "SALIDA" else COL["success"]
            self.tabla_mov.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(fila[0]), size=16, color=COL["primary"], weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(str(fila[1]), size=16, color=COL["text"])),
                        ft.DataCell(ft.Text(str(fila[2]), size=16, color=color_tipo, weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(str(fila[3]), size=16, color=COL["text"])),
                        ft.DataCell(ft.Text(str(fila[4]), size=16, color=COL["text_muted"]))
                    ]
                )
            )

    # creamos la funcion de buscar productos
    def buscar_producto(self):
        contenido = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Icon(ft.Icons.SEARCH, color=COL["accent"], size=34),
                        ft.Text("Buscar producto", size=30, color=COL["text"], weight=ft.FontWeight.BOLD)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                ),
                ft.Row(
                    controls=[
                        ft.Text("Ingrese el ID del producto.", size=18, color=COL["text_muted"]),
                        self.buscar_id,
                        boton("Buscar", self.buscar_producto_vista, color=COL["primary"], icon=ft.Icons.SEARCH)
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
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=18,
            scroll="auto",
            expand=True,
        )
        return contenido
    
    # creamos la tabla movimientos
    def tabla_movimientos(self):
        self.tabla_mov = ft.DataTable(
            heading_row_color=COL["accent"],
            heading_row_height=56,
            border=ft.Border.all(1, COL["border"]),
            border_radius=12,
            columns=[
                ft.DataColumn(ft.Text("ID", size=17, color="white", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Id_producto", size=17, color="white", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Tipo", size=17, color="white", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Cantidad", size=17, color="white", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Fecha", size=17, color="white", weight=ft.FontWeight.BOLD))
            ],
            rows=[]
        )
        self.cargar_movimientos_tabla()
        return ft.Container(
            content=ft.Column(
                controls=[
                    self.tabla_mov
                ],
                scroll="auto",
                expand=True,
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            ),
            width=650,
            height=500,
            bgcolor=COL["surface"],
            border_radius=14,
            padding=16,
            margin=10,
            border=ft.Border.all(1, COL["border"]),
            alignment=ft.Alignment.CENTER
        )
        
    def tab_buscar_vista(self, e):
        self.contenedor_principal.content = ft.SafeArea(
            expand=True,
            content=ft.Tabs(
                selected_index=0,
                length=2,
                expand=True,
                content=ft.Column(
                    expand=True,
                    controls=[
                        ft.TabBar(
                            label_color=COL["primary"],
                            indicator_color=COL["primary"],
                            tabs=[
                                ft.Tab(label="Buscar producto", icon=ft.Icons.LOOKS),
                                ft.Tab(label="ver productos", icon=ft.Icons.TABLE_BAR)
                            ]
                        ),
                        ft.TabBarView(
                            expand=True,
                            controls=[
                                ft.Container(
                                    expand=True,
                                    alignment=ft.Alignment.CENTER,
                                    content=self.buscar_producto()
                                ),
                                ft.Container(
                                    expand=True,
                                    alignment=ft.Alignment.CENTER,
                                    content=self.tabla_movimientos()
                                )
                            ]
                        )
                    ]
                )
            )
        )
        
    def vista_actualizar(self):
        contenido = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Icon(ft.Icons.UPDATE, color=COL["primary"], size=34),
                        ft.Text("Actualizar producto", size=30, color=COL["text"], weight=ft.FontWeight.BOLD)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                ),
                ft.Row(
                    controls=[
                        ft.Text("Ingrese el ID del producto.", size=18, color=COL["text_muted"]),
                        self.actualizar_id
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        self.texto_cantidad_actualizar,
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
                        boton("Actualizar producto", self.actualizar_vista_prd, color=COL["warning"], icon=ft.Icons.UPDATE)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=18,
        )
        return contenido
    
    def vista_salida(self):
        return ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Icon(ft.Icons.EXIT_TO_APP_OUTLINED, color=COL["danger"], size=34),
                        ft.Text("Salida del producto", color=COL["text"], size=30, weight=ft.FontWeight.BOLD)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                ),
                ft.Row(
                    controls=[
                        ft.Text("id del producto", size=18, color=COL["text_muted"]),
                        self.salida_id
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        ft.Text("Cantidad a retirar", size=18, color=COL["text_muted"]),
                        self.salida_cantidad
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        ft.Text("Precio del producto", size=18, color=COL["text_muted"]),
                        self.salida_precio
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),
                ft.Row(
                    controls=[
                        boton("Aceptar", self.actualizar_salida_prod, color=COL["danger"], icon=ft.Icons.CHECK)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=18,
        )
    
    def pestana_division_actualizar(self, e):
        self.contenedor_principal.content = ft.SafeArea(
                expand=True,
                content=ft.Tabs(
                    selected_index=0,
                    length=2,
                    expand=True,
                    content=ft.Column(
                        expand=True,
                        controls=[
                            ft.TabBar(
                                tabs=[
                                    ft.Tab(label="Entrada", icon=ft.Icons.ADD),
                                    ft.Tab(label="Salida", icon=ft.Icons.EXIT_TO_APP)
                                ],
                                label_color=COL["success"],
                                indicator_color=COL["success"]
                            ),
                            ft.TabBarView(
                                expand=True,
                                controls=[
                                    ft.Container(
                                        expand=True,
                                        alignment=ft.Alignment.CENTER,
                                        content=self.vista_actualizar()
                                    ),
                                    ft.Container(
                                        expand=True,
                                        alignment=ft.Alignment.CENTER,
                                        content=self.vista_salida()
                                    )
                                ]
                            )
                        ]
                    )
                )
            )
        self.page.update()
        
    def vista_eliminar(self, e):
        self.contenedor_principal.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Icon(ft.Icons.DELETE, color=COL["danger"], size=34),
                        ft.Text("Eliminar producto", size=30, color=COL["text"], weight=ft.FontWeight.BOLD)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                ),
                ft.Row(
                    controls=[
                        ft.Text("Ingrese el ID del producto.", size=18, color=COL["text_muted"]),
                        self.eliminar_id,
                        boton("Eliminar", self.dialogo_eliminar, color=COL["danger"], icon=ft.Icons.DELETE)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=18,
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
                self.entrada_nombre.value = ""
                self.entrada_descripcion.value = ""
                self.entrada_cantidad.value = ""
                self.entrada_precio.value = ""
            else:
                self.mensaje_error(mensaje)
        except Exception as e:
            self.mensaje_error("Error: ha ocurrido un problema al guardar el producto.")
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
        finally:
            self.page.update()
            
    @staticmethod
    def formatear_producto(fila):
        id_producto, nombre, descripcion, cantidad, precio = fila
        return (f"ID: {id_producto} | Nombre: {nombre} | Descripcion: {descripcion} "
                f"| Cantidad: {cantidad} | Precio: {precio}")

    def buscar_producto_vista(self, e):
        try:
            producto_buscar = self.buscar_id.value
            exito, resultado = self.logica.buscar_producto(producto_buscar)
            if exito:
                self.mensaje_exito(self.formatear_producto(resultado))
            else:
                self.mensaje_error(resultado)
        except Exception as e:
            self.mensaje_error("Error: ha ocurrido un problema al buscar el producto.")
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
        finally:
            self.buscar_id.value = ""
            self.cargar_productos_tabla()
            self.page.update()

    def dialogo_eliminar(self, e):
        id_producto = self.eliminar_id.value or "?"
        alerta = ft.AlertDialog(
            title=ft.Text("Confirmar eliminación", size=22, color=COL["danger"], weight=ft.FontWeight.BOLD),
            content=ft.Text(f"¿Estás seguro de que deseas eliminar el producto con ID {id_producto}?",
                            size=17, color=COL["text"]),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: self.page.pop_dialog(),
                              style=ft.ButtonStyle(color=COL["text_muted"])),
                ft.TextButton("Eliminar", on_click=self.confirmar_eliminar,
                              style=ft.ButtonStyle(color=COL["danger"]))
            ]
        )
        self.page.show_dialog(alerta)

    def confirmar_eliminar(self, e):
        self.page.pop_dialog()
        self.eliminar_vista(e)


    def eliminar_vista(self, e):
        try:
            id_eliminar = self.eliminar_id.value
            exito, mensaje = self.logica.eliminar_producto(id_eliminar)
            if exito:
                self.mensaje_exito(mensaje)
            else:
                self.mensaje_error(mensaje)
        except Exception as e:
            self.mensaje_error("Error: ha ocurrido un error al eliminar el producto.")
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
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
            self.mensaje_error("Error: ha ocurrido un error al iniciar sesion.")
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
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
            self.mensaje_error("Error: ha ocurrido un error al actualizar el producto.")
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
        finally:
            self.actualizar_id.value = ""
            self.actualizar_cantidad.value = ""
            self.actualizar_precio.value = ""
            self.page.update()          
            
    def actualizar_salida_prod(self, e):
        try:
            id_salida = self.salida_id.value
            cantidad_salida = self.salida_cantidad.value
            precio_salida = self.salida_precio.value
            
            exito, mensaje = self.logica.registrar_salida(id_salida, cantidad_salida, precio_salida)
            if exito:
                self.mensaje_exito(mensaje)
            else:
                self.mensaje_error(mensaje)
        except Exception as e:
            self.mensaje_error("Error: ha ocurrido un error al registrar la salida.")
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
        finally:
            self.salida_id.value = ""
            self.salida_cantidad.value = ""
            self.salida_precio.value = ""
            if hasattr(self, "tabla_productos"):
                self.cargar_productos_tabla()
            if hasattr(self, "tabla_mov"):
                self.cargar_movimientos_tabla()
            self.page.update()
            
    def crear_tabla_vista(self, e):
        try:
            exito, mensaje = self.logica.crear_tabla_lg()
            if exito:
                self.mensaje_exito(mensaje)
            else:
                self.mensaje_error(mensaje)
        except Exception as e:
            self.mensaje_error("Error: ha ocurrido un error al crear la tabla.") 
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
    
    def crear_tabla_mov(self, e):
        try:
            exito, mensaje = self.logica.crear_tabla_movimientos()
            if exito:
                self.mensaje_exito(mensaje)
            else:
                self.mensaje_error(mensaje)
        except Exception as e:
            self.mensaje_error("Error: ha ocurrido un error al crear la tabla.")
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())