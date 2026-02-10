from dataclasses import dataclass

@dataclass
class ChallengeTestResult:
    title: str
    passes: bool


@dataclass
class ChallengeTestResults:
    tests: list[ChallengeTestResult]
    passes: bool

@dataclass
class Challenge:
    chal_id: int
    title: str
    description: str
    flag: str
    solved: bool

    @classmethod
    def from_dict(cls, dic):
        return cls(chal_id=dic["chal_id"], title=dic["title"],
                   description=dic["description"], flag=dic["flag"], solved=False)

@dataclass
class Editor:
    code: str
    begin_edit: int
    end_edit: int
