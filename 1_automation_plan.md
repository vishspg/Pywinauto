# Windows Automation POC with PyWinAuto — Plan

## 1. Objective
Build a proof-of-concept (POC) that uses **PyWinAuto** to:
1. Launch a native Windows application.
2. Interact with it by sending mouse clicks (and a few keystrokes) to its controls.
3. Verify the interaction worked and clean up.

The target app for this POC is the built-in **Calculator** (`calc.exe`), a reliable choice available on every Windows machine and fully supported by the UIA backend.

## 2. Scope
- **In scope:** Launching an app, connecting to its window, clicking buttons, reading results, closing the app.
- **Out of scope:** Complex multi-window flows, image recognition, CI integration, packaging.

## 3. Prerequisites
| Requirement | Details |
|-------------|---------|
| OS | Windows 10 / 11 |
| Python | 3.8+ (64-bit recommended) |
| Package | `pywinauto` (installs `comtypes`, `pywin32` as deps) |
| Display | An interactive desktop session (automation drives the real UI) |

Install command:
```powershell
pip install pywinauto
```

## 4. Approach / Design
PyWinAuto supports two backends:
- **`uia`** (Microsoft UI Automation) — preferred for modern apps like the Windows 11 Calculator.
- **`win32`** (legacy) — for older Win32 apps.

This POC uses the **`uia`** backend.

### High-level flow
```
Start app (Application().start)
        │
        ▼
Connect to main window (window/top_window)
        │
        ▼
Wait until window is ready (visible/enabled)
        │
        ▼
Send clicks to buttons  ->  e.g. 7  +  3  =
        │
        ▼
Read the result field and validate (expect 10)
        │
        ▼
Close the application
```

## 5. Implementation Steps
1. **Setup**
   - Create and activate a virtual environment (optional but recommended).
   - Install `pywinauto`.

2. **Create the script** `2_calc_automation.py`:
   - Import `Application` from `pywinauto.application`.
   - Start Calculator: `Application(backend="uia").start("calc.exe")`.
   - Connect to the Calculator window (title contains "Calculator").
   - Wait for the window to be `ready`.
   - Click buttons by their automation IDs / names:
     - `num7Button`, `plusButton`, `num3Button`, `equalButton`.
   - Read the result text from the results display.
   - Assert/print the computed value (expecting `10`).

3. **Run & verify**
   - Execute `python 2_calc_automation.py`.
   - Observe Calculator opening and buttons being pressed automatically.
   - Confirm console output shows the expected result.

4. **Cleanup**
   - Close the Calculator window at the end of the script.

## 6. Deliverables
| File | Purpose |
|------|---------|
| `1_automation_plan.md` | This plan |
| `2_calc_automation.py` | The PyWinAuto automation script |
| `requirements.txt` (optional) | Pin `pywinauto` dependency |

## 7. Validation / Success Criteria
- Calculator launches automatically.
- Sequence `7 + 3 =` is entered via automated clicks.
- The result display shows **10**, and the script prints a success message.
- The app closes cleanly with no orphaned processes.

## 8. Risks & Mitigations
| Risk | Mitigation |
|------|------------|
| Control names differ across Windows versions | Use `print_control_identifiers()` to discover the correct automation IDs. |
| Timing issues (window not ready) | Use `wait("ready")` / `exists` with timeouts instead of fixed sleeps. |
| Session must be interactive | Run on a logged-in desktop, not a headless/service session. |
| Localized button names | Prefer stable `auto_id` over display text where possible. |

## 9. Next Steps (post-POC)
- Parameterize the calculation inputs.
- Add logging and screenshots on failure.
- Wrap steps into reusable functions / a small page-object style helper.
- Extend to a more complex target app (e.g., Notepad text entry + save).
