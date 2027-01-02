"""Smoke tests for AI Gym Trainer (run: .venv/bin/python test_smoke.py).

No webcam needed: detectors are fed synthetic landmarks with known angles.
Exit code 0 = all checks passed.
"""
import math
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

FAILURES = []


def check(name, cond, detail=""):
    status = "PASS" if cond else "FAIL"
    print(f"[{status}] {name} {detail}")
    if not cond:
        FAILURES.append(name)


class LM:
    def __init__(self, x, y, visibility=0.9):
        self.x, self.y, self.visibility = x, y, visibility


def landmarks_from(points):
    """points: {index: (x, y)} -> list of 33 LM (missing = (0,0,vis 0))."""
    lms = [LM(0.0, 0.0, 0.0) for _ in range(33)]
    for idx, (x, y) in points.items():
        lms[idx] = LM(x, y, 0.9)
    return lms


def pt(cx, cy, r, deg):
    a = math.radians(deg)
    return (cx + r * math.cos(a), cy + r * math.sin(a))


# --- 1. Angle math -------------------------------------------------------
from core.base_exercise import BaseExercise  # noqa: E402


class _Probe(BaseExercise):
    def process(self, landmarks):
        return {}

    def reset(self):
        self.reps = 0
        self.stage = None


p = _Probe()
check("angle right angle", abs(p.calculate_angle((1, 0), (0, 0), (0, 1)) - 90.0) < 1e-6)
check("angle straight", abs(p.calculate_angle((1, 0), (0, 0), (-1, 0)) - 180.0) < 1e-6)
check("angle zero-vector guard", p.calculate_angle((0, 0), (0, 0), (1, 1)) == 0.0)

# --- 2. Squat rep counting ----------------------------------------------
from detectors.squat import SquatDetector  # noqa: E402


def squat_frame(knee_deg):
    # Hip at (0.5,0.4); knee 0.2 below hip; ankle placed so hip-knee-ankle
    # angle == knee_deg. Shoulder placed for a neutral back angle.
    hip, knee = (0.5, 0.4), (0.5, 0.6)
    ankle = pt(knee[0], knee[1], 0.2, -90 + knee_deg)
    shoulder = (0.5, 0.15)
    return landmarks_from({
        11: shoulder, 12: shoulder, 23: hip, 24: hip,
        25: knee, 26: knee, 27: ankle, 28: ankle,
    })


d = SquatDetector()
d.process(squat_frame(170))
check("squat starts standing, no rep", d.reps == 0)
d.process(squat_frame(95))
check("squat reaches down stage", d.stage == "down")
d.process(squat_frame(170))
check("squat full cycle counts 1 rep", d.reps == 1, f"(reps={d.reps})")
d.process(squat_frame(140))
d.process(squat_frame(170))
check("squat partial rep not counted", d.reps == 1, f"(reps={d.reps})")

d2 = SquatDetector()
for ang in (170, 95, 170):
    frame = squat_frame(ang)
    frame[25].visibility = 0.5  # left knee occluded -> gate blocks counting
    frame[26].visibility = 0.5
    d2.process(frame)
check("squat visibility gate blocks counting", d2.reps == 0, f"(reps={d2.reps})")

# --- 3. Push-up / curl / press / lunge counting --------------------------
from detectors.pushup import PushUpDetector  # noqa: E402
from detectors.biceps_curl import BicepsCurlDetector  # noqa: E402
from detectors.shoulder_press import ShoulderPressDetector  # noqa: E402
from detectors.lunges import LungesDetector  # noqa: E402


def elbow_frame(elbow_deg):
    shoulder, elbow = (0.4, 0.4), (0.5, 0.55)
    # direction elbow->shoulder, rotated by (180 - elbow_deg) for the wrist
    base = math.degrees(math.atan2(shoulder[1] - elbow[1], shoulder[0] - elbow[0]))
    wrist = pt(elbow[0], elbow[1], 0.15, base + elbow_deg)
    return landmarks_from({
        11: shoulder, 12: shoulder, 13: elbow, 14: elbow,
        15: wrist, 16: wrist, 23: (0.5, 0.3), 24: (0.5, 0.3),
        25: (0.5, 0.5), 26: (0.5, 0.5), 27: (0.5, 0.75), 28: (0.5, 0.75),
    })


pu = PushUpDetector()
pu.process(elbow_frame(170))
pu.process(elbow_frame(80))
pu.process(elbow_frame(170))
check("push-up counts 1 rep", pu.reps == 1, f"(reps={pu.reps})")

curl = BicepsCurlDetector()
curl.process(elbow_frame(170))
curl.process(elbow_frame(40))
curl.process(elbow_frame(170))
check("curl counts 1 rep", curl.reps == 1, f"(reps={curl.reps})")

press = ShoulderPressDetector()
press.process(elbow_frame(80))
press.process(elbow_frame(170))
press.process(elbow_frame(80))
check("press counts 1 rep", press.reps == 1, f"(reps={press.reps})")

lg = LungesDetector()
for ang in (170, 95, 170):
    lg.process(squat_frame(ang))
check("lunge counts 1 rep", lg.reps == 1, f"(reps={lg.reps})")

# --- 4. Auth + DB (temp DB file) -----------------------------------------
os.environ["GYM_TEST_DB"] = os.path.join(tempfile.mkdtemp(), "test.db")
import services.persistence.exercise_repository as repo  # noqa: E402

repo._DB_PATH = os.environ["GYM_TEST_DB"]
repo._get_connection.clear()
repo.init_db()

u1 = repo.authenticate_user("alice", "secret123")
check("auth: new user created", u1 is not None and u1["username"] == "alice")
check("auth: correct password accepted",
      repo.authenticate_user("alice", "secret123") is not None)
check("auth: wrong password rejected",
      repo.authenticate_user("alice", "wrongpass") is None)
row = repo.get_user("alice")
check("auth: password stored hashed (not plaintext)",
      row["password_hash"] != "secret123" and "$" in row["password_hash"])

repo.add_exercise(u1["id"], "Squats", 10, 1, 42)
repo.add_exercise(u1["id"], "Squats", 10, 1, 38)
rows = repo.get_users_exercises(u1["id"])
check("db: same-day sets upsert into one row",
      len(rows) == 1 and rows[0]["reps"] == 20 and rows[0]["sets"] == 2
      and rows[0]["time"] == 80,
      f"(rows={len(rows)})")

# --- 5. Config completeness ----------------------------------------------
from services.config.workout_config import EXERCISE_OPTIONS, METRICS_FIELDS, POSE_CONNECTIONS, PROMPT  # noqa: E402

check("config: 5 exercises", len(EXERCISE_OPTIONS) == 5)
check("config: metrics fields for every exercise",
      set(METRICS_FIELDS) == set(EXERCISE_OPTIONS))
check("config: pose connections + prompt present",
      len(POSE_CONNECTIONS) == 18 and len(PROMPT) > 100)

# --- 6. Voice pipeline issue mapping (no network) ------------------------
from services.coaching.voice_pipeline import VoicePipeline  # noqa: E402


class _FakeLLM:
    def give_feedback(self, event, issue):
        return f"cue:{event}:{issue}"


class _FakeTTS:
    def speak(self, text, lang="en"):
        return b"mp3-bytes"


vp = VoicePipeline(_FakeLLM(), _FakeTTS())
out = vp.process_event("ongoing_form_check", "Squats",
                       {"depth_status": "TOO HIGH", "back_angle": 170})
check("voice: squat TOO HIGH produces cue",
      out is not None and "not deep enough" in out[1], f"({out})")
out2 = vp.process_event("ongoing_form_check", "Squats",
                        {"depth_status": "GOOD DEPTH", "back_angle": 170})
check("voice: no issue -> no cue (rate limit / no-op)", out2 is None)

print()
if FAILURES:
    print(f"FAILED {len(FAILURES)} check(s): {FAILURES}")
    sys.exit(1)
print("ALL CHECKS PASSED")