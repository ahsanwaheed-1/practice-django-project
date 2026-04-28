from django.conf import settings
from django.core.signals import setting_changed, request_finished
from django.db.models.signals import post_save, pre_save, pre_delete, post_delete
from django.core.exceptions import ValidationError
from django.dispatch import receiver
from django.core.mail import send_mail
from django.db import transaction
from django.test import override_settings
from .models import *

@receiver(setting_changed)
def my_settings_changed_handler(sender, setting, value, enter, **kwargs):
    print(f"Setting '{setting}' changed to '{value}'. Entering override: {enter}")

@receiver(request_finished)
def my_request_finished_handler(sender, **kwargs):
    print("Request finished! You can do cleanup now.")

@receiver(post_save, sender=CustomUser)
def my_pre_save_receiver(sender, instance, **kwargs):
    
    print("POST SAVE SIGNAL")
    def email_sending():
        send_mail(
            'WELCOME TO AUTH APP',
            f'Hi, \nWelcome to AUTH App\n',
            settings.EMAIL_HOST_USER,
            [instance.email],
            fail_silently=False
        )
    transaction.on_commit(email_sending)

@receiver(post_save, sender=CustomUser)
def create_profile(sender, instance, created, **kwargs):
    try:
        if created:
            Profile.objects.create(user=instance)
            print('****************')
            print("sending mail")
            print('****************')
            send_mail(
                    'WELCOME TO AUTH APP',
                    f'Hi, \nWelcome to AUTH App\n',
                    settings.EMAIL_HOST_USER,
                    [instance.email],
                    fail_silently=False
                )
    except ValidationError as e:
        print("Validation error:", e)

@receiver(pre_delete, sender=CustomUser)
def my_pre_delete_handler(sender, instance, using, **kwargs):
    try:
        print(f"About to delete instance: {instance.id} - {instance.email}")
    except ValidationError as e:
        print("Validation error:", e)

@receiver(post_delete, sender=CustomUser)
def my_pre_delete_handler(sender, instance, using, **kwargs):
    try:
        print(f"Instance deleted : {instance.id} - {instance.email}")
    except ValidationError as e:
        print("Validation error:", e)