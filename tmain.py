from core.db_cmd import db_operations 
from config_loader import main_config 

mconfig = main_config()
dbo = db_operations(mconfig.db_path)


dbo.verify_db()
 
