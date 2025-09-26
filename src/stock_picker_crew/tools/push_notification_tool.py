import os
from typing import Type

import requests
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class PushNotification(BaseModel):
    """A message to be sent to the user"""
    message: str = Field(..., description="The message to be sent to the user.")


class PushNotificationTool(BaseTool):
    name: str = "Send a Push Notification to User"
    description: str = (
        "This tool is used to send a push notification to the user."
    )
    args_schema: Type[BaseModel] = PushNotification

    def _run(self, message: str) -> str:
        print(f"Push: {message}")
        requests.post("https://api.pushover.net/1/messages.json",
                      data={
                          "user": os.getenv("PUSHOVER_USER"),
                          "token": os.getenv("PUSHOVER_TOKEN"),
                          "message": message
                      }
                      )
        return 'successfully sent push notification'
