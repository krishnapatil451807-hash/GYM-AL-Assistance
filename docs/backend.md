# Backend Documentation

Python `3.12` Streamlit application with MediaPipe PoseLandmarker (`pose_landmarker_full.task`, VIDEO mode), SQLite persistence, and optional Groq + gTTS voice coaching.

---

## 1. Package Structure

| Package / File | Responsibility | Key Classes / Files |
| :--- | :--- | :--- |
| `core` | Shared exercise logic: joint-angle calculation and rep/stage counting base | `BaseExercise` (`core/base_exercise.py`) |
| `detectors` | One detector per exercise, with angle thresholds and form checks | `SquatDetector`, `PushUpDetector`, `BicepsCurlDetector`, `ShoulderPressDetector`, `LungesDetector` |
| `services/vision` | Camera frames -> pose landmarks -> exercise metrics | `VideoProcessorClass` (`exercise_video_processor.py`) |
| `services/tracking` | Per-frame metric assembly for the selected exercise | `sync_metrics_update`, `METRICS_FIELDS` usage (`metrics.py`) |
| `services/auth` | Login wall shown before the planner | `login_wall.py` (`show_login_wall`) |
| `services/persistence` | SQLite users + workout history, password hashing | `exercise_repository.py` (`authenticate_user`, `create_user`, `add_exercise`, `get_users_exercises`) |
| `services/coaching` | Optional AI voice coach: LLM cue + text-to-speech | `VoicePipeline`, `llm.py`, `tts.py`, `voice_pipeline.py` |
| `services/config` | Exercise list, pose connections, metric fields, coach prompt | `workout_config.py` (`EXERCISE_OPTIONS`, `POSE_CONNECTIONS`, `METRICS_FIELDS`, `PROMPT`) |
| `services/state` | Streamlit session defaults | `session_defaults.py` |
| `services/ui` | Custom CSS / font loading | `style_loader.py`, `static/style.css`, `static/AdobeClean.otf` |
| `ml_models` | Pose estimation model file | `pose_landmarker_full.task` |

---

## 2. Implemented Features

### Authentication (`services/auth/login_wall.py`)
- New username: account is created automatically on first login.
- Password is stored as a salted SHA-256 hash (`salt$hexdigest`), never in plaintext.
- Wrong password for an existing username is rejected with `Incorrect password for this username.`
- Verification uses `secrets.compare_digest`. Legacy databases are migrated automatically (`ALTER TABLE users ADD COLUMN password_hash`).

### Exercise Detection (`detectors/`)
The user selects the exercise in the planner — there is no automatic exercise classifier. Each detector extends `BaseExercise` and counts reps with a two-stage machine (down/up or bent/straight).

| Exercise | Angle used | Down / bent stage | Up / straight stage |
| :--- | :--- | :--- | :--- |
| Squats | Knee angle (hip-knee-ankle) | `< 100°` | `>= 160°` |
| Push-ups | Elbow angle | `< 90°` | `> 160°` |
| Biceps Curls (Dumbbell) | Elbow angle | `< 50°` (curled up) | `> 160°` (down) |
| Shoulder Press | Elbow angle | `< 90°` (down) | `> 160°` (pressed up) |
| Lunges | Front-knee angle | `< 100°` | `> 160°` |

- Joint angle is calculated with the dot-product / `acos` method in `BaseExercise.calculate_angle`.
- A visibility gate (`>= 0.7` on the required landmarks) blocks counting when a joint is occluded.
- Form checks are rule-based per detector (e.g. squat depth `TOO HIGH`, back angle, elbow/body alignment) and exposed as metrics fields in `METRICS_FIELDS`.

### Vision Processing (`services/vision/exercise_video_processor.py`)
- Loads `ml_models/pose_landmarker_full.task` in VIDEO mode with confidences `0.7`.
- Receives browser camera frames through `streamlit-webrtc` (`webrtc_streamer`, SENDRECV mode).
- Returns `{'pose_detected': False}` safely when no person is in frame — no crash on blank frames.

### Persistence (`services/persistence/exercise_repository.py`)
- SQLite tables: `users` (`id`, `username`, `password_hash`, `created_at`) and `exercises` (`id`, `user_id`, `exercise`, `reps`, `sets`, `time`, `created_at`).
- `data.db` is auto-created on first run and must not be uploaded to GitHub (listed in `.gitignore`).
- Same-day workout sets upsert into one row: `INSERT ... ON CONFLICT ... DO UPDATE` keyed by `Date(created_at)`, so reps/sets/time accumulate instead of duplicating rows.

### Voice Coaching (`services/coaching/`)
- Optional. Set `GROQ_API_KEY` in `.env` or Streamlit secrets; without it the app still runs normally.
- `VoicePipeline` maps a form issue (e.g. squat `TOO HIGH`) to a short cue via Groq (`llama-3.3-70b-versatile`, prompt in `workout_config.PROMPT`), then speaks it with gTTS.
- No issue detected -> no cue (rate-limited no-op), so the coach does not spam.

---

## 3. Rep Counting Logic (`core/base_exercise.py`)

1. Calculate the joint angle from three landmarks (vertex in the middle).
2. Check visibility `>= 0.7` for all required landmarks; otherwise ignore the frame.
3. If angle crosses the "down/bent" threshold, set `stage = "down"`.
4. If angle then crosses the "up/straight" threshold while `stage == "down"`, increment `reps` by 1 and reset stage.
5. Partial movement (never reaching the down threshold) does not count as a rep.

Zero-vector guard: if a limb has zero length, `calculate_angle` returns `0.0` instead of dividing by zero.

---

## 4. Build, Format & Test Commands

Run inside the project root (`GYM-AL-Assistance/`):

```powershell
# Install dependencies (Windows PowerShell)
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# Check Python syntax
python -m compileall main.py core detectors services

# Run smoke tests (22 checks, no webcam needed)
python test_smoke.py

# Start the app
streamlit run main.py
```

Linux / Mac:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m compileall main.py core detectors services
python test_smoke.py
streamlit run main.py
```

Expected test output ends with:

```text
ALL CHECKS PASSED
```

CI (`.github/workflows/ci.yml`) runs the same syntax check + `python test_smoke.py` on every push and pull request.