import sys
import importlib


def load_submitted_module(user_id, chal_id):
    module_name = f"instance.submissions.challenge{chal_id}.submission_{user_id[-12:]}"
    if module_name in sys.modules:
        del sys.modules[module_name]

    return importlib.import_module(f".submission_{user_id[-12:]}", f"instance.submissions.challenge{chal_id}")
