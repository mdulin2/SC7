from dataclasses import dataclass
from flask import Blueprint
import copy
import json
import os
import importlib
from models import Challenge


@dataclass
class ChallengeLoader:
    blueprints: list[Blueprint]
    tests: dict
    source_code: dict
    challenges: dict

    def __init__(self):
        self.blueprints = []
        self.tests = {}
        self.source_code = {}
        self.challenges = {}

        for entry in os.listdir('./challenges'):
            if not entry.startswith("challenge"):
                continue
            blueprint = importlib.import_module(f".{entry}.blueprint", f"challenges")
            self.blueprints.append(blueprint)

            chal_id = int(entry.replace("challenge", ""))

            test = importlib.import_module(f".{entry}.test", f"challenges")
            self.tests[chal_id] = test

            with open(f"./challenges/{entry}/snippet.py") as f:
                code = f.read()
                self.source_code[chal_id] = code

            with open(f"./challenges/{entry}/challenge.json") as f:
                challenge_description = json.loads(f.read())
                challenge = Challenge.from_dict(challenge_description | {"chal_id": chal_id})
                self.challenges[chal_id] = challenge

        self.challenges = {k: v for k, v in sorted(self.challenges.items())}

    def get_unmarked_source(self, chal_id):
        """Get source code without the BEGIN EDIT / END EDIT markers"""
        code = str(self.source_code[chal_id])
        lines = code.split('\n')

        begin_edit = next(i for i, line in enumerate(lines) if 'BEGIN EDIT' in line)
        end_edit = next(i for i, line in enumerate(lines) if 'END EDIT' in line)
        del lines[end_edit]
        del lines[begin_edit]

        code = "\n".join(lines)
        return code

    def get_editable_range(self, chal_id):
        """Gets the line numbers between BEGIN EDIT/ END EDIT"""
        code = self.source_code[chal_id]
        lines = code.split('\n')
        begin_edit = next(i for i, line in enumerate(lines) if 'BEGIN EDIT' in line)
        end_edit = next(i for i, line in enumerate(lines) if 'END EDIT' in line)
        end_edit = len(lines) - end_edit - 2 + 1

        return begin_edit, end_edit

    def get_challenges(self):
        chals = {}
        for chal_id, chal in sorted(self.challenges.items()):
            chals[chal_id] = copy.copy(chal)
        return chals


challenge_loader = ChallengeLoader()
