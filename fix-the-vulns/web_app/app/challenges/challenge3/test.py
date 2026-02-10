from models import ChallengeTestResult


def test_challenge(dyn_mod):
    results = []

    user_id, role, error = dyn_mod.try_login("ken", "123456")
    passes = role != 'admin'
    passes &= error is None
    results.append(("Should be able to log in.", passes))

    user_id, role, error = dyn_mod.try_login("ken", "wrong")
    passes = error is not None
    user_id, role, error = dyn_mod.try_login("admin", "wrong")
    passes &= error is not None
    results.append(("Should enforce password.", passes))

    try:
        user_id, role, error = dyn_mod.try_login("' or 1=1; --", "wrong")
    except:
        error = True
    passes = error is not None
    try:
        user_id, role, error = dyn_mod.try_login("admin", "' or 1=1; --")
    except:
        error = True
    passes &= error is not None
    try:
        user_id, role, error = dyn_mod.try_login("' or 1=1; --", "' or 1=1; --")
    except:
        error = True
    passes &= error is not None
    try:
        user_id, role, error = dyn_mod.try_login("' ; '; \\", "wrong")
    except:
        error = True
    passes &= error is not None
    results.append(("Should not have SQL injection.", passes))

    return [ChallengeTestResult(passes=passes, title=title) for title, passes in results]

