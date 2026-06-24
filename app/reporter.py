import requests
import json
from abc import ABC, abstractmethod
from typing import List
from config import settings

class Reporter(ABC):
    @abstractmethod
    def report(self, ip: str) -> None:
        pass

class WebhookReporter(Reporter):
    def report(self, ip: str) -> None:
        if not settings.WEBHOOK_URL:
            return

        payload = {
            "content": f"Public IP changed to: {ip}"
        }
        try:
            requests.post(settings.WEBHOOK_URL, json=payload, timeout=10)
        except Exception as e:
            print(f"Error reporting to Webhook: {e}")

class DiscordWebhookReporter(Reporter):
    def report(self, ip: str) -> None:
        if not settings.DISCORD_WEBHOOK_URL:
            return

        payload = {
            "content": f"📢 **IP Update**: `{ip}`"
        }
        try:
            requests.post(settings.DISCORD_WEBHOOK_URL, json=payload, timeout=10)
        except Exception as e:
            print(f"Error reporting to Discord Webhook: {e}")

def get_reporters() -> List[Reporter]:
    reporters = []
    if settings.WEBHOOK_URL:
        reporters.append(WebhookReporter())
    if settings.DISCORD_WEBHOOK_URL:
        reporters.append(DiscordWebhookReporter())
    return reporters
