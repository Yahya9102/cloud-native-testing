import unittest
from src.users import add_user, delete_user

# ADD
#1-Testa att lägga till user funkar
#2-Tomt namn ska INTE gå att lägga till
#3-Dubletter ska INTE gå

#Delete
#4-Testa att ta bort en user
#5-Ta bort en användare som INTE finns


class TestUsers(unittest.TestCase):
    def setUp(self):
        self.users = []

    def test_add_new_user(self):
        ok = add_user(self.users, "Yahya")
        self.assertTrue(ok)
        self.assertIn("Yahya", self.users)


    def test_add_empty_user(self):
        ok = add_user(self.users, "  ")
        self.assertFalse(ok)
        self.assertEqual(len(self.users), 0)


    def test_add_user_reject_duplicate(self):
        add_user(self.users,"Yahya")
        ok = add_user(self.users, "Yahya")    

        self.assertFalse(ok)
        self.assertEqual(self.users.count("Yahya"), 1)


    def test_delete_user(self):
        add_user(self.users, "Rasmus")
        ok = delete_user(self.users, "Rasmus")
        
        self.assertTrue(ok)
        self.assertNotIn("Rasmus", self.users)


    def test_delete_missing_user(self):
        ok = delete_user(self.users, "Nobody")
        self.assertFalse(ok)