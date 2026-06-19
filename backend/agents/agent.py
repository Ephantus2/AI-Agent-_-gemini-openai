from .llm import client
from .tools import get_user_profile


class Agent:

    def run(self, message):

        if "profile" in message.lower():

            profile = get_user_profile(1)

            return (
                f"Username: {profile['username']}\n"
                f"Email: {profile['email']}"
            )

        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=message
        )

        return response.text