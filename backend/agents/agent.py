from .llm import client


class Agent:

    def run(self, message):

        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=message
        )

        return response.text