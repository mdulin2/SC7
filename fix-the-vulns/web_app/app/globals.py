from collections import namedtuple

from models import Challenge

G = namedtuple(
    'Global',
    [
        'sources', 'original_sources', 'port_start', 'challenge_editable_ranges', 'challenge_descriptions',
        'challenges_base_url', 'num_challenges', 'challenges'
    ]
)
G.original_sources = {}
G.sources = {}
G.challenge_editable_ranges = {}
G.port_start = 10000
G.challenge_descriptions = {
    1: {
        "title": "Input Validation",
        "description": "This bank has a terrible flaw in its bank transfer feature: it lets you \"transfer\" "
                       "a negative <code>amount</code> of money, stealing money from someone else! Add input "
                       "validation so that users cannot transfer a negative amount, while keeping the rest of the "
                       "application intact."
        ,
        "flag": "flag{12345}"
    } ,
    2: {
        "title": "Hidden Input",
        "description": "This store uses a hidden input as the source-of-truth for an item's price. This lets you "
                       "set the item's price by tampering with the HTML form! This weakness is called <em>reliance "
                       "on client-side controls</em>. The item's price should be fetched server-side. Can you fix it?",
        "flag": "flag{f67890}"
    },
    3: {
        "title": "SQL Injection",
        "description": "Can you fix the SQLi flaw?",
        "flag": "flag{f67890}"
    }
}
G.num_challenges = 3
G.challenges = [Challenge.from_dict(v | {"chal_id": k}) for k, v in G.challenge_descriptions.items()]
G.challenges_base_url = 'http://localhost'


def init_challenge_sources():
    for i in range(1, G.num_challenges+1):
        code = open(f'challenges/challenge{i}/snippet.py').read()
        G.original_sources[i] = code
        lines = code.split('\n')

        begin_edit = 0
        end_edit = 0
        for n, line in enumerate(lines):
            if 'BEGIN EDIT' in line:
                begin_edit = n
            if 'END EDIT' in line:
                end_edit = n

        del lines[end_edit]
        del lines[begin_edit]
        end_edit = len(lines)-end_edit+1
        code = "\n".join(lines)
        G.sources[i] = code
        G.challenge_editable_ranges[i] = (begin_edit, end_edit)


init_challenge_sources()
