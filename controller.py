import vgamepad as vg

class VirtualXboxController:
    def __init__(self):
        try:
            self.gamepad = vg.VX360Gamepad()
        except vg.exceptions.VGamepadError as e:
            raise RuntimeError(
                "Virtuellen Controller konnte nicht erstellt werden. "
                "Ist der ViGEmBus-Treiber installiert?"
            ) from e

    @staticmethod
    def is_driver_installed():
        """True, wenn ein virtueller Controller angelegt werden kann."""
        try:
            test = vg.VX360Gamepad()
            test.reset()
            del test
            return True
        except:
            return False

    # ... restliche Methoden unverändert (update, reset, set_...)
    def update(self):           self.gamepad.update()
    def reset(self):            self.gamepad.reset(); self.update()
    def set_trigger_left(self, v):  self.gamepad.left_trigger_float(v)
    def set_trigger_right(self, v): self.gamepad.right_trigger_float(v)
    def set_axis_lx(self, v):      self.gamepad.left_joystick_float(v, 0.0)
    def press_button(self, b):     self.gamepad.press_button(b)
    def release_button(self, b):   self.gamepad.release_button(b)