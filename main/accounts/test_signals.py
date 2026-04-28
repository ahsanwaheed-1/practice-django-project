from django.test import TestCase
from unittest.mock import patch
from .models import CustomUser
from django.conf import settings

class UserSignalsTest(TestCase):
    
    @patch('accounts.signals.send_mail')
    def test_email_sending_on_user_creation(self, mock_send_mail):
        CustomUser.objects.create_user(email='Y2o8k@example.com', password='testpassword')

        mock_send_mail.assert_called_once_with(
            'WELCOME TO AUTH APP',
            f'Hi, \nWelcome to AUTH App\n',
            settings.EMAIL_HOST_USER,
            ['Y2o8k@example.com'],
            fail_silently=False
        )


    