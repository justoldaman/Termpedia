import kivy

from kivy.app import App
from kivy.lang import Builder
#from kivy.uix.label import Label

# essencial kivy
from kivy.uix.gridlayout import GridLayout

class home_screen(GridLayout):
    pass

class App(App):
    def build(self):
        Builder.load_file("home_screen.kv")
        return home_screen()

if __name__ == "__main__":
    App().run()
