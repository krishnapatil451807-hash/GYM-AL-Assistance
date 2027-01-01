# Frontend Documentation

Streamlit `1.54` single-page application (`main.py`) with `streamlit-webrtc` live camera, custom CSS (`static/style.css`) and the AdobeClean font (`static/AdobeClean.otf`).

---

## 1. Screens & Flow (`main.py`)

| Screen | When shown | Component / File | Status |
| :--- | :--- | :--- | :--- |
| Login wall | Not logged in (`st.session_state.user is None`) | `show_login_wall()` in `services/auth/login_wall.py` | ✅ Live |
| Workout planner | Logged in, workout not started | Exercise selectbox + Sets / Reps inputs in `main.py` | ✅ Live |
| Live workout | `workout_started` is true | `webrtc_streamer` camera + metrics + history table in `main.py` | ✅ Live |
| Sidebar | Always after login | Exercise info, metrics, End Workout button | ✅ Live |

### Screen Guards
- `show_login_wall()` — Blocks the planner until `authenticate_user(username, password)` returns a user. Wrong password shows `Incorrect password for this username.` and stays on the login screen.
- Planner — Requires a selected exercise from `EXERCISE_OPTIONS` (5 exercises) plus Sets and Reps-per-set values before **Start Workout** is enabled.

---

## 2. Key Implemented Features

### Login (`services/auth/login_wall.py`)
- Username + password fields and a **START WORKOUT** button.
- First login with a new username creates the account automatically.
- Existing username with a wrong password is rejected — the password is no longer ignored.

### Workout Planner (`main.py`)
- Exercise selectbox: Squats, Push-ups, Biceps Curls (Dumbbell), Shoulder Press, Lunges.
- Number inputs for **Sets** and **Reps per Set**.
- **Start Workout** sets `workout_started = True` and initializes reps, stage, and session metrics from `services/state/session_defaults.py`.

### Live Camera Workout (`main.py` + `services/vision/`)
- Browser camera via `webrtc_streamer` in SENDRECV mode (`VideoProcessorClass`).
- Pose skeleton drawn from `POSE_CONNECTIONS` (18 pairs) in `services/config/workout_config.py`.
- Live metrics panel updates every frame through `sync_metrics_update` (`services/tracking/metrics.py`) — angle values and form status text per exercise (e.g. squat `depth_status`, `back_angle`).
- Rep counter, current stage, and set progress shown while exercising.

### History Table (`main.py`)
- After each set, the workout is saved with `add_exercise(...)` and shown in a table from `get_users_exercises(user_id)`.
- Same-day sets merge into one row (reps/sets/time added), not duplicate rows.

### Voice Coach (optional, `services/coaching/`)
- If `GROQ_API_KEY` is set, form cues are spoken aloud through the browser.
- Without a key, the camera workout, rep counting, and history work exactly the same — voice is an add-on, not a requirement.

---

## 3. Shared UI Pieces

- `services/ui/style_loader.py` — Loads `static/style.css` and the AdobeClean font.
- `static/style.css` — Custom theme for the Streamlit pages.
- `services/state/session_defaults.py` — Default `st.session_state` values (user, workout flags, angle/status metric fields, `workout_completed`) so no key is missing on first render.

---

## 4. Development & Verification Scripts

Run inside the project root (`GYM-AL-Assistance/`):

```powershell
# Start the Streamlit app (Windows PowerShell)
.venv\Scripts\activate
streamlit run main.py

# Run smoke tests (22 checks, no webcam needed)
python test_smoke.py
```

```bash
# Linux / Mac
source .venv/bin/activate
streamlit run main.py
python test_smoke.py
```

Open the printed local URL (usually `http://localhost:8501`), allow camera permission when starting a workout, and keep your full body in frame with good lighting for accurate counting.