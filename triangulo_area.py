import flet as ft
import math

def main(page: ft.Page):
    page.title = "Calculadora de Área do Triângulo"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 20
    
    # Campos de entrada
    base_input = ft.TextField(
        label="Base do triângulo",
        hint_text="Digite a base",
        keyboard_type=ft.KeyboardType.NUMBER,
        width=300,
        border_color=ft.colors.BLUE_400,
        focused_border_color=ft.colors.BLUE_600,
    )
    
    altura_input = ft.TextField(
        label="Altura do triângulo",
        hint_text="Digite a altura",
        keyboard_type=ft.KeyboardType.NUMBER,
        width=300,
        border_color=ft.colors.GREEN_400,
        focused_border_color=ft.colors.GREEN_600,
    )
    
    # Campo de resultado
    resultado_text = ft.Text(
        "Resultado aparecerá aqui",
        size=18,
        weight=ft.FontWeight.BOLD,
        color=ft.colors.GREY_600,
        text_align=ft.TextAlign.CENTER,
    )
    
    # Função para calcular a área
    def calcular_area(e):
        try:
            base = float(base_input.value)
            altura = float(altura_input.value)
            
            if base <= 0 or altura <= 0:
                resultado_text.value = "Erro: Valores devem ser positivos!"
                resultado_text.color = ft.colors.RED_500
            else:
                area = (base * altura) / 2
                resultado_text.value = f"Área do triângulo: {area:.2f} unidades²"
                resultado_text.color = ft.colors.GREEN_600
                
        except ValueError:
            resultado_text.value = "Erro: Digite valores numéricos válidos!"
            resultado_text.color = ft.colors.RED_500
        
        page.update()
    
    # Função para limpar campos
    def limpar_campos(e):
        base_input.value = ""
        altura_input.value = ""
        resultado_text.value = "Resultado aparecerá aqui"
        resultado_text.color = ft.colors.GREY_600
        page.update()
    
    # Botões
    calcular_btn = ft.ElevatedButton(
        "Calcular Área",
        on_click=calcular_area,
        style=ft.ButtonStyle(
            color=ft.colors.WHITE,
            bgcolor=ft.colors.BLUE_600,
            padding=20,
        ),
        width=300,
        height=50,
    )
    
    limpar_btn = ft.OutlinedButton(
        "Limpar",
        on_click=limpar_campos,
        style=ft.ButtonStyle(
            color=ft.colors.GREY_700,
            border_color=ft.colors.GREY_400,
        ),
        width=300,
        height=50,
    )
    
    # Container principal
    main_container = ft.Container(
        content=ft.Column(
            controls=[
                # Título
                ft.Text(
                    "📐 Calculadora de Área do Triângulo",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    color=ft.colors.BLUE_800,
                    text_align=ft.TextAlign.CENTER,
                ),
                
                ft.Divider(height=20, color=ft.colors.TRANSPARENT),
                
                # Fórmula
                ft.Container(
                    content=ft.Text(
                        "Fórmula: Área = (Base × Altura) ÷ 2",
                        size=16,
                        color=ft.colors.GREY_700,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    padding=15,
                    bgcolor=ft.colors.BLUE_50,
                    border_radius=10,
                    border=ft.border.all(1, ft.colors.BLUE_200),
                ),
                
                ft.Divider(height=30, color=ft.colors.TRANSPARENT),
                
                # Campos de entrada
                base_input,
                ft.Divider(height=20, color=ft.colors.TRANSPARENT),
                altura_input,
                
                ft.Divider(height=30, color=ft.colors.TRANSPARENT),
                
                # Botões
                calcular_btn,
                ft.Divider(height=15, color=ft.colors.TRANSPARENT),
                limpar_btn,
                
                ft.Divider(height=30, color=ft.colors.TRANSPARENT),
                
                # Resultado
                ft.Container(
                    content=resultado_text,
                    padding=20,
                    bgcolor=ft.colors.GREY_100,
                    border_radius=10,
                    border=ft.border.all(1, ft.colors.GREY_300),
                    width=300,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=20,
        bgcolor=ft.colors.WHITE,
        border_radius=20,
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=15,
            color=ft.colors.BLACK_12,
            offset=ft.Offset(0, 5),
        ),
    )
    
    page.add(main_container)

if __name__ == "__main__":
    ft.app(target=main, view=ft.AppView.WEB_BROWSER)