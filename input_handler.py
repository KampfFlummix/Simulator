import keyboard
from config import KEY_MAP, Action, ACTION_INTENSITY
from controller import VirtualXboxController
from vgamepad import XUSB_BUTTON

ACTION_BUTTON_MAP = {
    Action.BTN_A: XUSB_BUTTON.XUSB_GAMEPAD_A,
    Action.BTN_B: XUSB_BUTTON.XUSB_GAMEPAD_B,
    Action.BTN_X: XUSB_BUTTON.XUSB_GAMEPAD_X,
    Action.BTN_Y: XUSB_BUTTON.XUSB_GAMEPAD_Y,
}

class InputMapper:
    def __init__(self, controller: VirtualXboxController):
        self.controller = controller
        self.active_keys = set()
        self.running = False

    def start(self):
        self.running = True
        try:
            keyboard.hook(self._on_key_event)
        except Exception as e:
            raise RuntimeError(
                "Tastatur-Hook konnte nicht gesetzt werden. "
                "Eventuell Administrator-Rechte erforderlich."
            ) from e

    def stop(self):
        keyboard.unhook_all()
        self.running = False

    def _normalize_key(self, key_name: str) -> str:
        """Vereinheitlicht Shift-Tasten auf 'shift' und konvertiert zu Kleinbuchstaben."""
        if 'shift' in key_name.lower():
            return 'shift'
        return key_name.lower()

    def _on_key_event(self, event):
        if not self.running:
            return
        key = self._normalize_key(event.name)
        if event.event_type == keyboard.KEY_DOWN:
            self.active_keys.add(key)
        elif event.event_type == keyboard.KEY_UP:
            self.active_keys.discard(key)
        self._update_controller()

    def _update_controller(self):
        # Sammle alle aktiven Aktionen und deren Intensitäten
        action_values = {}  # Action -> aktueller Gesamtwert
        for key in self.active_keys:
            action = KEY_MAP.get(key)
            if action is None:
                continue
            intensity = ACTION_INTENSITY.get(action, 0.0)
            action_values[action] = action_values.get(action, 0.0) + intensity

        # Analoge Werte berechnen (auf [0.0, 1.0] bzw. [-1.0, 1.0] clippen)
        rt = min(action_values.get(Action.RT, 0.0), 1.0)
        lt = min(action_values.get(Action.LT, 0.0), 1.0)

        pos_x = action_values.get(Action.LS_X_POS, 0.0)
        neg_x = action_values.get(Action.LS_X_NEG, 0.0)
        ls_x = max(-1.0, min(1.0, pos_x - neg_x))

        # Zustand auf den Controller anwenden
        self.controller.set_trigger_right(rt)
        self.controller.set_trigger_left(lt)
        self.controller.set_axis_lx(ls_x)

        # Buttons setzen/lösen
        for action, button in ACTION_BUTTON_MAP.items():
            if action in action_values:
                self.controller.press_button(button)
            else:
                self.controller.release_button(button)

        self.controller.update()