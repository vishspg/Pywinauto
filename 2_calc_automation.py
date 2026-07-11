"""
PyWinAuto POC: Automate the Windows Calculator.

Launches Calculator, performs 7 + 3 = via automated clicks using the UIA
backend, validates the result is 10, and closes the app.

Run:
    python 2_calc_automation.py
"""

import sys
import time

from pywinauto.application import Application
from pywinauto.timings import Timings


def run_calc_automation():
    # Be a little more patient with UI timing.
    Timings.window_find_timeout = 20

    print("Starting Calculator (calc.exe)...")
    # calc.exe on modern Windows is a launcher that spawns the real UWP app,
    # so we start it and then connect to the actual Calculator window.
    Application(backend="uia").start("calc.exe")
    time.sleep(2)

    app = Application(backend="uia").connect(title_re="Calculator", timeout=20)
    dlg = app.window(title_re="Calculator")
    dlg.wait("visible ready", timeout=20)
    print("Calculator window is ready.")

    # Click the sequence: 7 + 3 =
    print("Sending clicks: 7 + 3 =")
    dlg.child_window(auto_id="num7Button", control_type="Button").click_input()
    dlg.child_window(auto_id="plusButton", control_type="Button").click_input()
    dlg.child_window(auto_id="num3Button", control_type="Button").click_input()
    dlg.child_window(auto_id="equalButton", control_type="Button").click_input()
    time.sleep(1)

    # Read the result display.
    result_text = ""
    try:
        result_ctrl = dlg.child_window(auto_id="CalculatorResults", control_type="Text")
        result_text = result_ctrl.window_text()
    except Exception as exc:  # noqa: BLE001 - POC-level diagnostics
        print(f"Could not read result control directly: {exc}")

    print(f"Raw result text: '{result_text}'")

    # Result text is typically like "Display is 10".
    digits = "".join(ch for ch in result_text if ch.isdigit())
    success = digits == "10"

    if success:
        print("SUCCESS: 7 + 3 = 10 as expected.")
    else:
        print(f"WARNING: expected 10 but parsed '{digits}' from result.")

    # Clean up.
    print("Closing Calculator...")
    dlg.close()

    return success


if __name__ == "__main__":
    try:
        ok = run_calc_automation()
    except Exception as exc:  # noqa: BLE001 - surface any automation failure
        print(f"ERROR during automation: {exc}")
        sys.exit(1)

    sys.exit(0 if ok else 2)
