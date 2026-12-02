from core.db_cmd import db_operations 
from config_loader import main_config 


mconfig = main_config()
dbo = db_operations(mconfig.db_path)


#dbo.add_term("test","A container which can be closed by a cap, and is generally used to store liquids","container")
print(dbo.search_term("bottle"))
