

def gather_user_info_view()->dict:
    """ this view will gather user information 
    (i.e. First Name, Last Name, email address
    and password)
    """

    info = {}
    info["first_name"] = input("Enter your first name: ")
    info["last_name"] = input("Enter your last name: ")
    info["email"] = input("Enter your email: ")
    info["password"] = input("Enter your last password: ")

    return info
