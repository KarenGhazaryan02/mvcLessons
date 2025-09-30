from .view import get_login_credentials
from .model import validate_credentials

def login_user()->None:
    """ This controller will handle user registration 
    It will gather user info from registration view
    and will save gathered info in database
    """
    print ("---- Login to the system ----")
    user_info = get_login_credentials()
    result = validate_credentials(user_info)

    print("Login Successfull")