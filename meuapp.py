import random
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.lang import Builder
Builder.load_file("filme.kv")



# TELA DE BOAS VINDAS
class TelaBoasVindas(Screen):
    def ir_para_sugestao(self):
        nome = self.ids.nome_input.text.strip()
        if nome:
            self.manager.get_screen("sugestao").set_nome(nome)
            self.manager.current = "sugestao"

# TELA DE SUGESTÃO
class TelaSugestao(Screen):
    filmes = {
        "Ação": ["Matrix", "John Wick", "Velozes e Furiosos", "Mad Max"],
        "Comédia": ["As Branquelas", "Se Beber Não Case", "Click", "Minha Mãe é uma Peça"],
        "Animação": ["Toy Story", "Shrek", "Procurando Nemo", "Divertida Mente"],
    }

    def set_nome(self, nome):
        self.ids.label_boas_vindas.text = f"EAE {nome}, ESCOLHA UM GENERO "

    def sugerir_filme(self):
        genero = self.ids.spinner.text
        if genero in self.filmes:
            self.ids.label_filme.text = f"SUGESTÃO: {random.choice(self.filmes[genero])}"
        else:
            self.ids.label_filme.text = " SELECIONA UM GENERO"

# MAIN APP
class FilmeApp(App):
    def build(self):
        sm = ScreenManager(transition=FadeTransition(duration=0.5))  # Transição animada
        sm.add_widget(TelaBoasVindas(name="boasvindas"))
        sm.add_widget(TelaSugestao(name="sugestao"))
        return sm

if __name__ == "__main__":
    FilmeApp().run()
