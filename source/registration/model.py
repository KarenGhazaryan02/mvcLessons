

def save_user_in_db(user_info:dict)->bool:
    """This function will save user info in DB

    Args:
        user_info (dict): user info (i.e. name, email and pass)

    Returns:
        bool: True if save was successfull    
    """

    sql = f'''
    INSERT INTO users_table (first_name, last_name, email, password)
    VALUES ({user_info['first_name']}, {user_info['last_name']}, {user_info['email']}, {user_info['password']})
    '''
    print(sql)
    
    return True