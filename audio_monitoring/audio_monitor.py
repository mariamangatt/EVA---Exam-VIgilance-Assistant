import sounddevice as sd
import numpy as np
from datetime import datetime
import os
import time

# =========================
# CONFIG
# =========================
SAMPLE_RATE = 16000
BLOCK_DURATION = 0.5  # seconds
VOLUME_MULTIPLIER = 1.08  # sensitivity

# =========================
# LOG SETUP
# =========================
os.makedirs("logs", exist_ok=True)
LOG_FILE = "logs/audio.log"

def log_event(event):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} - {event}\n")

# =========================
# CALIBRATION
# =========================
print("🎤 Calibrating background noise... stay silent")
calibration_data = sd.rec(
    int(SAMPLE_RATE * 3),
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype="float32"
)
sd.wait()

noise_floor = np.mean(np.abs(calibration_data))
THRESHOLD = noise_floor * VOLUME_MULTIPLIER

print(f"✅ Noise floor: {noise_floor:.8f}")
print(f"✅ Threshold set to: {THRESHOLD:.8f}")
log_event(f"Calibration complete | Threshold={THRESHOLD}")

# =========================
# MONITORING LOOP
# =========================
speech_counter = 0
print("🎙️ Audio monitoring started (Ctrl + C to stop)")

try:
    while True:
        audio_block = sd.rec(
            int(SAMPLE_RATE * BLOCK_DURATION),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="float32"
        )
        sd.wait()

        volume = np.mean(np.abs(audio_block))
        print(f"Volume: {volume:.8f}")

        if volume > THRESHOLD:
            speech_counter += 1
            log_event("Sound detected")
            print("⚠️ ALERT: Sound detected")

            if speech_counter >= 5:
                log_event("Continuous talking detected")
                print("🚨 ALERT: Continuous talking")
        else:
            speech_counter = 0

        time.sleep(0.2)

except KeyboardInterrupt:
    print("\n🛑 Audio monitoring stopped")
    log_event("Monitoring stopped manually")
