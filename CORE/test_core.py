from core.data_manager import load_json
from core.config import USERS_FILE
from core.users import create_user, authenticate

#creation de fichier users.json 
print(create_user("admin","1234"))
print(authenticate("admin","1234"))

