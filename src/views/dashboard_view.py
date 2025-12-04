import flet as ft
from src.controllers.ingreso_controller import IngresoController
from src.controllers.gasto_controller import GastoController
from src.controllers.deuda_controller import DeudaController
from src.controllers.ahorro_controller import AhorroController
from src.config import COLORS

# =====================================================
# LÓGICA DE NEGOCIO
# =====================================================

def obtener_datos():
    try:
        ingresos = IngresoController.listar()
        gastos = GastoController.listar()
        deudas = DeudaController.listar()
        ahorros = AhorroController.listar()
    except:
        ingresos = [{"monto": 5000}]
        gastos = [{"monto": 1500}]
        deudas = [{"monto_total": 1000, "monto_pagado": 200}]
        ahorros = [{"monto_actual": 800, "monto_meta": 5000}]

    total_ingresos = sum(i.get("monto", 0) for i in ingresos)
    total_gastos = sum(g.get("monto", 0) for g in gastos)
    total_deuda = sum(d.get("monto_total", 0) - d.get("monto_pagado", 0) for d in deudas)

    ahorro_actual = sum(a.get("monto_actual", 0) for a in ahorros)
    total_meta = sum(a.get("monto_meta", 0) for a in ahorros) or 1

    progreso_total = ahorro_actual / total_meta
    saldo_final = total_ingresos - total_gastos - total_deuda
    proyeccion_futura = saldo_final * 1.05

    return {
        "total_ingresos": total_ingresos,
        "total_gastos": total_gastos,
        "total_deuda": total_deuda,
        "ahorro_actual": ahorro_actual,
        "total_meta": total_meta,
        "progreso_total": progreso_total,
        "saldo_final": saldo_final,
        "proyeccion_futura": proyeccion_futura
    }


# =====================================================
# COMPONENTES VISUALES
# =====================================================

def crear_tarjeta_principal(saldo_final):
    return ft.Container(
        height=180,
        border_radius=30,
        padding=30,
        gradient=ft.LinearGradient(
            colors=["#1A5276", "#2C3E50"],
            begin=ft.alignment.top_left, end=ft.alignment.bottom_right
        ),
        shadow=[ft.BoxShadow(blur_radius=35, spread_radius=5, offset=ft.Offset(0, 3))],
        content=ft.Column(
            spacing=10,
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text("Saldo disponible (Neto)", size=20, color="white60"),
                ft.Text(f"${saldo_final:,.2f}", size=45, weight="bold", color="white")
            ]
        )
    )


def crear_tarjeta_indicador(titulo, valor, Icono, Color1, Color2):
    return ft.Container(
        height=140,
        padding=20,
        border_radius=20,
        gradient=ft.LinearGradient(
            colors=[Color1, Color2],
            begin=ft.alignment.top_left, end=ft.alignment.bottom_right
        ),
        shadow=[ft.BoxShadow(blur_radius=25, spread_radius=3, offset=ft.Offset(0, 2))],
        content=ft.Column(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(titulo, size=16, color="white"),
                        ft.Icon(Icono, size=28, color="white"),
                    ]
                ),
                ft.Text(f"${valor:,.2f}", size=30, weight="bold", color="white")
            ]
        )
    )


def crear_tarjeta_ahorro(ahorro_actual, total_meta, progreso_total):
    porcentaje = progreso_total * 100
    return ft.Container(
        bgcolor="white",
        border_radius=25,
        padding=25,
        shadow=[ft.BoxShadow(blur_radius=20, spread_radius=3, offset=ft.Offset(0, 2))],
        content=ft.Column(
            spacing=15,
            controls=[
                ft.Text("Meta de Ahorros", size=20, weight="bold",
                        color=COLORS.get("success", "#2ECC71")),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(f"{porcentaje:.1f}% Completado",
                                size=18, weight="bold",
                                color=COLORS.get("success", "#2ECC71")),
                        ft.Text(f"${ahorro_actual:,.2f} / ${total_meta:,.2f}",
                                size=16, color="#6B7280")
                    ]
                ),
                ft.ProgressBar(
                    value=progreso_total,
                    height=10,
                    color=COLORS.get("success", "#2ECC71")
                ),
            ]
        )
    )


def crear_grafico_flujo(total_ingresos, total_gastos):
    max_value = max(total_ingresos, total_gastos, 100)
    return ft.BarChart(
        bar_groups=[
            ft.BarChartGroup(
                x=0,
                bar_rods=[ft.BarChartRod(
                    to_y=total_ingresos,
                    color=COLORS.get("success", "#2ECC71"),
                    width=40,
                    border_radius=5)]
            ),
            ft.BarChartGroup(
                x=1,
                bar_rods=[ft.BarChartRod(
                    to_y=total_gastos,
                    color=COLORS.get("danger", "#E74C3C"),
                    width=40,
                    border_radius=5)]
            )
        ],
        bottom_axis=ft.ChartAxis(
            labels=[
                ft.ChartAxisLabel(value=0, label=ft.Text("Ingresos")),
                ft.ChartAxisLabel(value=1, label=ft.Text("Gastos")),
            ],
            labels_size=30
        ),
        left_axis=ft.ChartAxis(show_labels=False),
        max_y=max_value * 1.2,
        horizontal_grid_lines=ft.ChartGridLines(interval=max_value / 4),
        interactive=False
    )


# =====================================================
# DASHBOARD – ORGANIZADO Y CENTRADO
# =====================================================

def dashboard_view(page: ft.Page):

    page.scroll = True
    page.bgcolor = "#F0F2F5"
    page.padding = 25

    datos = obtener_datos()
    chart_flujo = crear_grafico_flujo(datos["total_ingresos"], datos["total_gastos"])

    # ICONOS Y COLORES
    Icono_Ingresos = ft.Icons.ACCOUNT_BALANCE_WALLET_ROUNDED
    Icono_Gastos = ft.Icons.SHOPPING_CART_ROUNDED
    Icono_Deudas = ft.Icons.WARNING_ROUNDED
    Icono_Proyeccion = ft.Icons.AUTORENEW_ROUNDED

    Color_In1, Color_In2 = "#2ECC71", "#27AE60"
    Color_Gas1, Color_Gas2 = "#E74C3C", "#C0392B"
    Color_De1, Color_De2 = "#F39C12", "#E67E22"
    Color_Pr1, Color_Pr2 = "#8E44AD", "#9B59B6"

    # HEADER
    header = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            ft.Column(
                controls=[
                    ft.Text("GESTOR DE FINANZAS\nBienvenido Miguel Torres",
                            size=28, weight="bold"),
                    ft.Text("Revisión general de tu estado financiero.",
                            size=16, color="#6B7280")
                ]
            ),
            ft.Container(
                width=55,
                height=55,
                bgcolor="white",
                border_radius=55,
                shadow=[ft.BoxShadow(blur_radius=12, spread_radius=3,
                                     offset=ft.Offset(0, 2))],
                alignment=ft.alignment.center,
                content=ft.Icon(ft.Icons.ACCOUNT_CIRCLE, size=40)
            )
        ]
    )

    # TARJETAS
    indicadores = ft.ResponsiveRow(
        spacing=20,
        controls=[
            ft.Container(
                crear_tarjeta_indicador("Ingresos", datos["total_ingresos"],
                                         Icono_Ingresos, Color_In1, Color_In2),
                col={"xs": 12, "sm": 6, "md": 4}
            ),
            ft.Container(
                crear_tarjeta_indicador("Gastos", datos["total_gastos"],
                                         Icono_Gastos, Color_Gas1, Color_Gas2),
                col={"xs": 12, "sm": 6, "md": 4}
            ),
            ft.Container(
                crear_tarjeta_indicador("Deudas", datos["total_deuda"],
                                         Icono_Deudas, Color_De1, Color_De2),
                col={"xs": 12, "sm": 6, "md": 4}
            ),
            ft.Container(
                crear_tarjeta_indicador("Proyección", datos["proyeccion_futura"],
                                         Icono_Proyeccion, Color_Pr1, Color_Pr2),
                col={"xs": 12, "sm": 6, "md": 4}
            ),
        ]
    )

    #  ORGANIZADO, CENTRADO Y ALINEADO
    return ft.Container(
        alignment=ft.alignment.top_center,
        content=ft.Column(
            spacing=30,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[

                ft.Container(content=header, width=1100),

                ft.Container(
                    content=crear_tarjeta_principal(datos["saldo_final"]),
                    width=1100
                ),

                ft.Container(
                    content=ft.Text("Resumen de Transacciones",
                                    size=22, weight="bold"),
                    width=1100
                ),

                ft.Container(content=indicadores, width=1100),

                ft.Container(
                    content=ft.Text("Metas y Progreso",
                                    size=22, weight="bold"),
                    width=1100
                ),

                ft.Container(
                    width=1100,
                    content=ft.ResponsiveRow(
                        spacing=20,
                        controls=[
                            ft.Container(
                                crear_tarjeta_ahorro(
                                    datos["ahorro_actual"],
                                    datos["total_meta"],
                                    datos["progreso_total"]
                                ),
                                col={"xs": 12, "md": 6}
                            ),
                            ft.Container(
                                ft.Column([
                                    ft.Text("Gráfico de Flujo de Efectivo",
                                            size=18, weight="bold"),
                                    chart_flujo
                                ]),
                                padding=20,
                                bgcolor="white",
                                border_radius=25,
                                shadow=[ft.BoxShadow(blur_radius=20,
                                                     spread_radius=3,
                                                     offset=ft.Offset(0, 2))],
                                col={"xs": 12, "md": 6}
                            )
                        ]
                    )
                )
            ]
        )
    )
