"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

A reusable one-line formula for consistent AI animation: lock the
character, lock the sound, lock the quality -- then let the story move.

Why it works: audiences forgive a simple plot, but they never forgive a
hero who changes faces, voices, or lighting between shots. Lock the
three things that must never drift, and every frame stays on-model.
"""

FORMULA = (
    "Character Lock (same seed + reference sheet + fixed palette) + "
    "Sound Lock (one voice, one score, synced SFX) + "
    "Quality Lock (same model, same resolution, same frame rate) = "
    "an animated character your audience recognises in frame one, "
    "every single time."
)


def main() -> None:
    print(FORMULA)


if __name__ == "__main__":
    main()
