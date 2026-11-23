import json

config_file = "config.json"

class main_config():
    with open(config_file,'r') as f:
            config = json.load(f)
        
    def __init__(self):
        self.db_path = self.config["db-path"]
    

    

    
