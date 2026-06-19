from rest_framework.views import APIView
from rest_framework.response import Response

from agents.agent import Agent


class ChatView(APIView):

    def post(self, request):

        message = request.data["message"]

        agent = Agent()

        answer = agent.run(message)

        return Response({
            "answer": answer
        })