# Best AI Video Formula for Animation — make.fun entry

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Jonyzsiu/makefun-ai-video-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Jonyzsiu/makefun-ai-video-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A program that writes one compact, repeatable formula for AI animation
video to `/output/entry.txt` — the artifact for make.fun's
"Best AI Video Formula for Animation — Lock Character, Sound & Quality"
bounty ($2 in USDC).

The formula names a prompt template, a step-by-step workflow, the tool
chain and exact settings, and locks all three things the bounty asks
for: the character (one character sheet, fixed seed 42, one reference
image carried into every scene), the sound (one voice per character,
a rain loop plus piano in C major at 72 BPM, Milo's meow reused as the
same clip), and the visual quality (9:16, 1080x1920, 24fps, Pixar-style
3D, soft warm light, locked camera). It is then applied scene by scene
to the bounty's example story, *Milo the Orange Cat and the Rain
Lantern*, and ends with how consistency carries from one scene to the
next (each scene's last frame becomes the next scene's reference image).

## Run

```sh
python3 main.py   # writes /output/entry.txt (955 chars, UTF-8)
```

The output is a fixed string in the program: nothing is fetched and
nothing is random, so repeated runs produce byte-identical output.

## License

MIT — see `LICENSE`.
