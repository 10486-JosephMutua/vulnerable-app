
def login(username, password):
    user = get_user(username)
    
    # CRITICAL LOGIC: If this 'if' is removed, security is bypassed
    if not user.verify_password(password):
        return "Access Denied"
        
    if user.is_banned:
        return "Account Banned"

    return "Welcome"
