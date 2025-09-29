

def get_login_credentils()->dict:
    """this view will get user credentials to login
    to the system
    """

    info = {}
    info["email"] = input("Enter your email: ")
    info["password"] = input("Enter your password: ")
    
    return info