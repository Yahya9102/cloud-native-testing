import pytest
from src.users import add_user, delete_user

# ADD
#1-Testa att lägga till user funkar
#2-Tomt namn ska INTE gå att lägga till
#3-Dubletter ska INTE gå

#Delete
#4-Testa att ta bort en user
#5-Ta bort en användare som INTE finns

@pytest.fixture
def users_list():
    return []


def test_add_new_user(users_list):
    ok = add_user(users_list, "Yahya")
    assert ok is True
    assert "Yahya" in users_list


def test_add_empty_user(users_list):
    ok = add_user(users_list, "  ")
    assert ok is False
    assert len(users_list) == 0    


def test_add_duplicate_user(users_list):
    add_user(users_list, "Martin")
    ok = add_user(users_list, "Martin")
    assert ok is False
    assert users_list.count("Martin") == 1


def test_delete_user(users_list):
    add_user(users_list, "Robert")
    ok = delete_user(users_list, "Robert")
    assert ok is True
    assert "Robert" not in users_list    

def test_delete_missing_user(users_list):
    ok = delete_user(users_list, "Nobody")
    assert ok is False