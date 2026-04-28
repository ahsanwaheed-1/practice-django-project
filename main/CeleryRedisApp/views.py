from django.http import HttpResponse
from .forms import FeedbackForm
from django.views.generic.edit import FormView
from django.views.generic.base import TemplateView
from django.shortcuts import render
from .tasks import *

class FeedbackFormView(FormView):
    template_name = "feedback.html"
    form_class = FeedbackForm
    success_url = "/success/"
    def form_valid(self, form):
        form.send_email()
        return super().form_valid(form)

def SuccessView(request):
    return render(request, 'success.html')

def countView(request):
    countFromTen.delay()
    return HttpResponse("DONE")

