def add_user(users, name):
    cleaned = name.strip()
    if cleaned == "":
        return False
    if cleaned in users:
        return False
    users.append(cleaned)
    return True


def delete_user(users, name):
    cleaned = name.strip()
    if cleaned in users:
        users.remove(cleaned)
        return True
    return False


