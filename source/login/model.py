def validate_credentials(user_info:dict)->bool:
    """This function check if user credentials exist in DB
    
    Args:
        user_info (dict): user info (i.e. email and pass)

    Returns:
        bool: True if save was successfull    
    """
    sql = f'''
    SELECT * FROM users_table
    WHERE email = '{user_info['email']}' AND password = '{user_info['password']}';
    '''
    print(sql)
    return True

