from challenges.challenge4.app import get_user_info

"""
Note: get_user_info returns the user info as a dict
{
    "name": "Hacker McHackerface",
    "bio": "I like long walks on the beach and popping root shells.",
    "role": "EMPLOYEE",
}
"""


def update_user_profile(form):
    user = get_user_info()

    # BEGIN EDITABLE

    user.update(form.to_dict(flat=True))

    # END EDITABLE

    return user
