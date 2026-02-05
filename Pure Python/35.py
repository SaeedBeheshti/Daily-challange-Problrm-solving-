def is_identifier(str):
    if not str:
        return False
    if not (str[0].isalpha() or str[0] == '_'):
        return False
    if str[0].isdigit():
        return False
    if str=='':
        return False
    else:
        return True

print(is_identifier("var_1__Int"))