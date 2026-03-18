VALID_TRANSITIONS = {

    "neu": ["analyse"],

    "analyse": ["angebot"],

    "angebot": ["gesendet"],

    "gesendet": ["gewonnen", "verloren"],

    "gewonnen": [],
    "verloren": []
}


def can_transition(current_state: str, new_state: str) -> bool:

    allowed = VALID_TRANSITIONS.get(current_state, [])

    return new_state in allowed


def next_state_after_analysis():
    return "analyse"


def next_state_after_offer():
    return "angebot"


def next_state_after_send():
    return "gesendet"