from pathlib import Path

ENTRY = """LOCK-3: same Milo/sound/look tomorrow.
Tools: Flux sheet; Kling/Runway image-to-video; ElevenLabs; Suno+DAW; CapCut. Clips: 9:16 1080x1920, 24fps, 5s, seed 4217, motion 4/10, slow push, Pixar-style 3D, warm light, total <=180s.
Character lock: 3-view sheet + same reference image/scene; paste "Milo, small orange tabby, big green eyes, blue knitted scarf". Drift? Reject, rerun ref+seed, motion 3.
Template: [Milo lock]+[action]+[place]+[camera]+[light]+"no text/extra limbs, same scarf".
Sound lock: one ElevenLabs voice ID=Milo warm meow; rain bed -24dB; same 4-note piano motif; -14 LUFS/-1dBTP; subtitles <=0.3s; safe-bleed; end card >=5s. Clips? Lower bed.
Milo scenes: 1 "walks alone, gentle rain, unlit lantern, blue-grey"; 2 "lantern glows warm gold, rain to sparkles"; 3 "shares light with friends under one big umbrella".
Continuity: last frame N=first-frame ref N+1; freeze seed/style/voice/motif, change only action+light; freeze locks, vary moment: Milo stays Milo."""

def validate(text: str) -> None:
    assert 1 <= len(text) <= 1000, len(text)
    for token in ("seed 4217", "reference image", "voice ID", "-14 LUFS", "1080x1920", "Milo scenes"):
        assert token in text, token

def main() -> None:
    validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
