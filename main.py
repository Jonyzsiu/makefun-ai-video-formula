#!/usr/bin/env python3
"""Best AI Video Formula for Animation - make.fun entry (program/v1).

Writes one compact, repeatable formula for AI animation video to
/output/entry.txt, the artifact the house gate scores: UTF-8 text,
1-1000 characters, not only whitespace. The formula names its prompt
template, workflow, tool chain and exact settings, locks character,
sound and quality, and applies itself scene by scene to the bounty
example story, Milo the Orange Cat and the Rain Lantern. The text is
a fixed string in the program; nothing is fetched and nothing is
random, so both graded runs produce byte-identical output.
"""

import os

TEXT = (
    "AI VIDEO FORMULA: LOCK CHARACTER, SOUND, QUALITY\n"
    "Template: '[Pixar 3D] [SHEET] seed 42 ref IMG, [ACTION], "
    "[CAMERA], [LIGHT], motion 3/10, 9:16 24fps'\n"
    "Steps: sheet+seed+ref -> 3 scene prompts -> video -> voice -> "
    "mix -> export.\n"
    "Character: Milo = small orange tabby, big green eyes, blue "
    "knitted scarf. Same sheet + seed 42 + ref image in every prompt, "
    "never retyped; last frame of each scene is the next ref.\n"
    "Tools: Midjourney ref; Runway Gen-4 img2video seed 42 motion "
    "3/10; ElevenLabs 1 voice/character stability 0.6; CapCut mix "
    "-14 LUFS.\n"
    "Sound: 1 voice/character; rain loop + piano C major 72 BPM all "
    "scenes; Milo's meow = same clip.\n"
    "Quality: 9:16 1080x1920 24fps Pixar 3D, soft warm light, locked "
    "camera, no shake.\n"
    "Milo and the Rain Lantern: S1 walks alone in gentle rain, "
    "lantern unlit. S2 lantern glows warm gold, rain turns to "
    "sparkles. S3 shares the light with friends under one big "
    "umbrella. Same sheet, seed, ref, voice, rain, piano in all three."
)


def main():
    # Guard: enforce the house gate before writing anything, so a bad
    # text fails loudly here instead of scoring 0 in the sandbox.
    text = TEXT
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"text is {len(text)} chars, gate needs 1-1000")
    if not text.strip():
        raise SystemExit("text is only whitespace, gate needs real text")
    if "seed 42" not in text or "Milo" not in text:
        raise SystemExit("formula must lock the character and name Milo")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
