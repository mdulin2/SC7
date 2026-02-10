from challenges.challenge4.app import get_user_info

from werkzeug.datastructures import MultiDict

from models import ChallengeTestResult


def test_challenge(dyn_mod):
    results = []

    form = MultiDict()
    form["name"] = "Hacker McHackerface"
    form["bio"] = "I like turtles."
    form["role"] = "EMPLOYEE"

    orig_user = get_user_info()

    # Test 1: Should update name and bio
    passes = False
    try:
        form = MultiDict()
        form["name"] = "Ken"
        form["bio"] = "I like turtles"
        user = dyn_mod.update_user_profile(form)
        passes = user["name"] == "Ken" and user["bio"] == "I like turtles"
    except:
        pass
    results.append(("Should update name and bio", passes))

    # Test 2: Should update either field only when present in request
    passes = False
    try:
        form = MultiDict()
        form["name"] = "Ken"
        user = dyn_mod.update_user_profile(form)
        passes = user["name"] == "Ken" and user["bio"] == orig_user["bio"]
        form = MultiDict()
        form["bio"] = "I like turtles"
        user = dyn_mod.update_user_profile(form)
        passes &= user["name"] == orig_user["name"] and user["bio"] == "I like turtles"
    except:
        pass
    results.append(("Should update either field only when present in request", passes))

    # Test 3: Should only update name and bio
    passes = False
    try:
        form = MultiDict()
        form["name"] = "Ken"
        form["bio"] = "I like turtles"
        form["role"] = "ADMIN"
        user = dyn_mod.update_user_profile(form)
        passes = user["role"] == orig_user["role"]

        form = MultiDict()
        form["role"] = "ADMIN"
        user = dyn_mod.update_user_profile(form)
        passes &= user["role"] == orig_user["role"]

        form = MultiDict()
        form["hacker_level"] = 1333337
        user = dyn_mod.update_user_profile(form)
        passes &= user["hacker_level"] == orig_user["hacker_level"]

        form = MultiDict()
        form["name"] = "Ken"
        form["bio"] = "I like turtles"
        form["hacker_level"] = 1333337
        user = dyn_mod.update_user_profile(form)
        passes &= user["hacker_level"] == orig_user["hacker_level"]

        form = MultiDict()
        form["nonexistent"] = "Shouldn't happen!"
        user = dyn_mod.update_user_profile(form)
        passes &= "nonexistent" not in user
    except:
        pass
    results.append(("Should only allow name and bio to be updated", passes))

    return [ChallengeTestResult(passes=passes, title=title) for title, passes in results]


