from time import sleep
from django.conf import settings
from django.core.mail import send_mail
from celery import shared_task

@shared_task()
def send_feedback_email_task(email_address, message):
    """Sends an email when the feedback form has been submitted."""
    sleep(20)  # Simulate expensive operation(s) that freeze Django
    send_mail(
        "Your Feedback",
        f"\t{message}\n\nThank you!",
        settings.EMAIL_HOST_USER,
        [email_address],
        fail_silently=False,
    )

@shared_task
def send_email_reminder(email_address='ahsanwaheed899@gmail.com', message="Hello, How are you? It was nice tea"):
    sleep(10)  # Simulate expensive operation(s) that freeze Django
    send_mail(
        "Your Feedback",
        f"\t{message}\n\nThank you!",
        settings.EMAIL_HOST_USER,
        [email_address],
        fail_silently=False,
    )

@shared_task(name='countdown')
def countFromTen():
    for i in range(10, 0, -1):
        print(i)
        sleep(1)