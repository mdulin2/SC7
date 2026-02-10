from flask import session


def get_user_info():
    user = {
        "name": "Hacker McHackerface",
        "bio": "I like long walks on the beach and popping root shells.",
        "role": "EMPLOYEE",
        "hacker_level": 1337,
    }

    return dict(user)

