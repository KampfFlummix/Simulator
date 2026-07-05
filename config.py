from enum import Enum, auto

class Action(Enum):
    RT = auto()          # Rechter Trigger
    LT = auto()          # Linker Trigger
    LS_X_NEG = auto()    # Linker Stick X negativ (links)
    LS_X_POS = auto()    # Linker Stick X positiv (rechts)
    BTN_A = auto()
    BTN_B = auto()
    BTN_X = auto()
    BTN_Y = auto()

# Tastaturbelegung (Tastennamen wie von 'keyboard' geliefert, normalisiert)
KEY_MAP = {
    'w': Action.RT,
    's': Action.LT,
    'a': Action.LS_X_NEG,
    'd': Action.LS_X_POS,
    'space': Action.BTN_A,
    'shift': Action.BTN_B,   # linke oder rechte Shift-Taste
    'e': Action.BTN_X,
    'q': Action.BTN_Y,
}

# Intensität für jede analoge Action (wird addiert, später Clamping)
ACTION_INTENSITY = {
    Action.RT: 1.0,
    Action.LT: 1.0,
    Action.LS_X_NEG: 1.0,   # Betrag, wird später subtrahiert
    Action.LS_X_POS: 1.0,
}