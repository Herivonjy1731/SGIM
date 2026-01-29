from core.data_manager import load_json
from core.config import USERS_FILE
from core.users import create_user
from core.auth import authenticate
from core.session import login, logout, is_authenticated

login("vonjy","1234")
print(is_authenticated())

logout()
print(is_authenticated())
