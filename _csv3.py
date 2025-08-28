import flet as ft
import csv

def main(page:ft.Page):
    page.title = "cadastro login"
    page.theme_mode = "dark"
    
    def clique(e):
        valor_login = texto_login.value
        valor_senha = texto_senha.value
        with open("dados3.csv", "a", newline="") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow([valor_login,valor_senha])
        resultado.value = f"Usuario cadastrado com sucesso! \n {valor_login} \n {valor_senha}"
        resultado.color = "GREEN"
        page.update()

        
    texto_login = ft.TextField(label="login")
    texto_senha = ft.TextField(label="senha",password=True,can_reveal_password=True)
    resultado = ft.Text(size=20)
    
    botao = ft.ElevatedButton("cadastro",on_click=clique)





    page.add(texto_login,texto_senha,resultado,botao)

ft.app(target=main)

