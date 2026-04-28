from django.test import TestCase
from django.contrib.auth import get_user_model

User = get_user_model()

def add_two_nums(a,b):
    return a+b

class TestExample(TestCase):
    def test_add_two_nums(self):
        self.assertEqual(add_two_nums(2,3),5)

    @classmethod
    def setUpTestData(self):
        self.user = User.objects.create_user(
            email="ahsanwaheed899@gmail.com", 
            password="ahsan1234", 
        )

    def test_create_user(self):
        self.assertTrue(self.user)



# # accounts/tests/test_emails.py
# from django.test import TestCase
# from django.contrib.auth import get_user_model
# from django.core.exceptions import ValidationError

# User = get_user_model()

# class EmailValidationTests(TestCase):

#     def test_valid_emails_are_accepted(self):
#         valid_emails = [
#             "user@example.com",
#             "USER@EXAMPLE.COM",            # domain lower ho jayega
#             "first.last@example.co.uk",
#             "user+tag@example.io",
#             "user_name-123@example.org",
#             "u@e.co",                      # short but valid
#             "mixed.Case+123@Example.COM",
#         ]
#         for email in valid_emails:
#             with self.subTest(email=email):
#                 u = User.objects.create_user(email=email, password="x")
#                 # Manager domain ko lowercase karega
#                 self.assertTrue(u.pk)
#                 self.assertTrue(u.email.endswith("@example.com") or "@" in u.email)

#     def test_invalid_emails_raise_on_full_clean(self):
#         """
#         Note: Model level pe EmailField ki validation tab chalti hai jab aap
#         model par .full_clean() call karte ho (ya ModelForm use karte ho).
#         Sirf objects.create_user() se DB-level tak ja sakta hai bina format validate kiye,
#         jab tak aap manager ya model clean() me validation add na karo.
#         """
#         invalid_emails = [
#             "plainaddress",
#             "no-at-sign.example.com",
#             "user@",
#             "@example.com",
#             "user@@example.com",
#             "user@exa mple.com",          # space
#         ]
#         for email in invalid_emails:
#             with self.subTest(email=email):
#                 u = User(email=email)
#                 # password set karna optional hai yahan
#                 with self.assertRaises(ValidationError):
#                     u.full_clean()  # EmailField format validate karega

#     def test_email_normalization_domain_only(self):
#         """
#         Aapke manager me BaseUserManager.normalize_email() use ho raha hai,
#         jo by default **domain** ko lowercase karta hai.
#         Local-part (before @) same rehta hai.
#         """
#         u = User.objects.create_user(email="User+Tag@EXAMPLE.COM", password="x")
#         self.assertEqual(u.email, "User+Tag@example.com")  # domain lowercased

#     def test_uniqueness_simple(self):
#         """
#         Unique constraint ensure karta hai ke EXACT same email dobara create na ho.
#         Case-insensitivity local-part par by default guaranteed nahi hoti.
#         """
#         User.objects.create_user(email="user@example.com", password="x")
#         with self.assertRaises(Exception):
#             User.objects.create_user(email="user@example.com", password="y")

#     def test_case_sensitivity_local_part_current_manager(self):
#         """
#         Is test se yeh highlight hota hai ke agar aap sirf domain lower karte ho,
#         to "User@example.com" aur "user@example.com" DB/engine collation par depend karega.
#         Zyada tar cases me yeh DONO different samjhe ja sakte hain (unique pass ho sakta hai).
#         Agar aap case-insensitive uniqueness chahte ho, manager me full lower kar dein.
#         """
#         User.objects.create_user(email="User@example.com", password="x")
#         # Yeh doosra create ho bhi sakta hai (DB collation par depend karta he),
#         # isliye safe expectation: allowed unless aapne manager me .lower() kiya ho.
#         try:
#             User.objects.create_user(email="user@example.com", password="y")
#             created_second = True
#         except Exception:
#             created_second = False

#         # Hum yahan sirf document kar rahe hain current behavior ko:
#         self.assertIn(created_second, [True, False])  # replace with your desired policy

