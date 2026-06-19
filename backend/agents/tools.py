from django.contrib.auth.models import User


def get_user_profile(user_id):

    user = User.objects.get(id=user_id)

    return {
        "username": user.username,
        "email": user.email
    }


TOOLS = [
    {
        "name": "get_user_profile",
        "description": "Get profile information for a user",
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {
                    "type": "integer"
                }
            },
            "required": ["user_id"]
        }
    }
]