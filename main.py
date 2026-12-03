from pathlib import Path

from kivy.app import App
from kivy.lang import Builder
from kivy.properties import DictProperty, StringProperty
from kivy.resources import resource_add_path
from kivy.uix.screenmanager import ScreenManager

from config_loader import main_config

# importing screens
from gui.screens.home_screen import home_screen

BASE_DIR = Path(__file__).resolve().parent
screens = BASE_DIR / "gui" / "screens"
print(BASE_DIR)

# main app class
class TermpediaApp(App):
    mc = main_config()
    theme = DictProperty(mc.load_theme(mc.theme_name))
    
    def build(self):
        Builder.load_file(f"{screens}/home_screen.kv")
        return home_screen()
        
if __name__ == "__main__":
    TermpediaApp().run()

