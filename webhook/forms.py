from django import forms


class WebhookForm(forms.Form):
    platform = forms.ChoiceField(
        choices=[
            ("telegram", "Telegram"),
            ("bale", "Bale"),
        ]
    )

    token = forms.CharField()

    webhook_url = forms.URLField()
