from rest_framework.test import APITestCase, APIClient
from .views import *
from .models import CustomUser

class TestRegisterView(APITestCase):

    def setUp(self):
        
        self.user_data = {
            'email':'ahsanwaheed899@gmail.com',
            'password':'ahsan1234',
            'confirm_password':'ahsan1234'
        }

        self.url = reverse('register')
        self.client = APIClient()

        
        
