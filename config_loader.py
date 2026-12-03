import json
import tomllib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
config_file = BASE_DIR / "config.json"
themes_dir = BASE_DIR / "gui" / "themes"

class main_config():
    def __init__(self):
        with open(config_file,'r') as f:
            self.config = json.load(f)
            
        self.db_path = self.config["db-path"]
        self.theme_name = self.config["theme"]
    

    def load_theme(self, theme_name:str | None = None) -> dict:
        """
            Load a .toml theme file from theme folder 
            Args:
                theme_name: name of the theme to use

            Return: 
                theme dict
        """    
        if theme_name is None:
            theme_name = self.theme_name
        
        theme_file = themes_dir / f"{theme_name}.toml" # exact theme file

        if not theme_file.exists():
            theme_path = themes_dir / "light.toml"
            theme_name = "light"

        with open(theme_file, 'rb') as f:
            self.theme = tomllib.load(f)
            theme_name = self.theme['meta']['name']

        self.theme_name = theme_name
        
        return self.theme

    def save_theme(self, theme_name:str) -> dict:
        """
            switch theme, update json.config and return new theme dict

            Args:
                theme_name: name of theme to use

            Return:
                returns the dict of new theme
        """
        new_theme = self.load_theme(theme_name)
        self.config['theme'] = theme_name

        with open (config_file, 'w', encoding="utf-8") as f:
            json.dump(self.config, f, indent=4)

        return new_theme



if __name__ == "__main__":
    mc = main_config()
    print(mc.load_theme('dark'))        
    
