import flet as ft
from moneyAdvicer import pegar_cotacao

def main(page):
    page.title = "Cotação de Moedas"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.padding = 20

    moeda_input = ft.TextField(
        label="Código da moeda (ex: USD, EUR)",
        hint_text="Digite USD, EUR, GBP...",
        text_align=ft.TextAlign.CENTER,
        width=250,
        capitalization=ft.TextCapitalization.CHARACTERS,
    )

    resultado = ft.Text(
        "",
        size=18,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER,
        width=300,
    )

    def buscar_cotacao(e):
        codigo = moeda_input.value.strip().upper()
        if not codigo:
            resultado.value = "⚠️ Insira o código da moeda."
            page.update()
            return

        resultado.value = "⏳ Consultando..."
        page.update()

        cotacao = pegar_cotacao(codigo)

        if cotacao is not None:
            resultado.value = "✅ {}/BRL: R$ {:.2f}".format(codigo, cotacao)
        else:
            resultado.value = "❌ Moeda '{}' não encontrada.".format(codigo)

        page.update()

    moeda_input.on_submit = buscar_cotacao

    botao_buscar = ft.ElevatedButton(
        "Buscar Cotação",
        on_click=buscar_cotacao,
        width=200,
    )

    layout = ft.Column(
        [
            ft.Text("💰 Cotação em Tempo Real", size=24, weight=ft.FontWeight.BOLD),
            ft.Divider(height=20),
            moeda_input,
            ft.Container(height=10),
            botao_buscar,
            ft.Container(height=20),
            resultado,
            ft.Container(height=20),
            ft.Text(
                "💡 Dica: Use USD, EUR, GBP, ARS ou BTC",
                size=12,
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=10,
    )

    page.add(layout)
    moeda_input.focus()

if __name__ == "__main__":
    ft.app(target=main)