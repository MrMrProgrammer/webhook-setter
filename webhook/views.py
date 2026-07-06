import requests

from django.shortcuts import render

from .forms import WebhookForm


def index(request):
    result = None

    if request.method == "POST":
        form = WebhookForm(request.POST)

        if form.is_valid():
            platform = form.cleaned_data["platform"]
            token = form.cleaned_data["token"]
            webhook_url = form.cleaned_data["webhook_url"]

            if platform == "telegram":
                api_url = (
                    f"https://api.telegram.org/"
                    f"bot{token}/setWebhook"
                )
            else:
                api_url = (
                    f"https://tapi.bale.ai/"
                    f"bot{token}/setWebhook"
                )

            response = requests.post(
                api_url,
                json={
                    "url": webhook_url
                },
                timeout=10,
            )

            result = response.json()

    else:
        form = WebhookForm()

    return render(
        request,
        "webhook/index.html",
        {
            "form": form,
            "result": result,
        },
    )
