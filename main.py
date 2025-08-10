import flet as ft
from typing import Optional


def main(page: ft.Page) -> None:
    page.title = "Área do Triângulo"
    page.window_width = 390
    page.window_height = 800
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 16
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    titulo = ft.Text("Calculadora de Área do Triângulo", weight=ft.FontWeight.BOLD, size=22, text_align=ft.TextAlign.CENTER)

    base_input = ft.TextField(
        label="Base (em unidades)",
        hint_text="Ex.: 10.5",
        keyboard_type=ft.KeyboardType.NUMBER,
        autofocus=True,
        text_align=ft.TextAlign.LEFT,
        expand=False,
    )

    altura_input = ft.TextField(
        label="Altura (em unidades)",
        hint_text="Ex.: 7.2",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.LEFT,
        expand=False,
    )

    resultado_texto = ft.Text("", size=18, weight=ft.FontWeight.W_600)

    def validar_numero(valor: str) -> Optional[float]:
        if valor is None:
            return None
        valor = valor.strip().replace(",", ".")
        if valor == "":
            return None
        try:
            return float(valor)
        except ValueError:
            return None

    def calcular_area(_):
        base = validar_numero(base_input.value)
        altura = validar_numero(altura_input.value)

        erros: list[str] = []
        if base is None or base <= 0:
            erros.append("Informe uma base válida (> 0).")
        if altura is None or altura <= 0:
            erros.append("Informe uma altura válida (> 0).")

        if erros:
            resultado_texto.value = "\n".join(erros)
            resultado_texto.color = ft.colors.RED_600
        else:
            area = (base * altura) / 2
            resultado_texto.value = f"Área = {area:.4f} (unidades²)"
            resultado_texto.color = ft.colors.GREEN_700
        page.update()

    botao_calcular = ft.ElevatedButton(
        text="Calcular área",
        icon=ft.icons.CALCULATE,
        on_click=calcular_area,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
    )

    limpar_button = ft.OutlinedButton(
        text="Limpar",
        icon=ft.icons.CLEAR,
        on_click=lambda _: (
            setattr(base_input, "value", ""),
            setattr(altura_input, "value", ""),
            setattr(resultado_texto, "value", ""),
            page.update(),
        ),
    )

    conteudo = ft.ResponsiveRow(
        controls=[
            ft.Container(
                content=ft.Column(
                    [
                        titulo,
                        ft.Divider(opacity=0.0),
                        base_input,
                        altura_input,
                        ft.Row([botao_calcular, limpar_button], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ft.Divider(height=10, opacity=0.0),
                        resultado_texto,
                    ],
                    tight=True,
                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                ),
                col={'xs': 12, 'sm': 8, 'md': 6, 'lg': 4},
                padding=16,
                border_radius=16,
                bgcolor=ft.colors.WHITE,
            )
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    page.add(conteudo)


if __name__ == "__main__":
    ft.app(target=main)