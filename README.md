# KAIT Studio / Would you ship these together?

**[Watch the 29-second run](https://raw.githubusercontent.com/hee55e/kait-proof/master/railmoth/studio.mp4) · [Try the Studio card](https://hee55e.github.io/kait-public/) · [Get the poster](railmoth/poster.png) · [Get the square](railmoth/square.png)**

[![RAILMOTH — one brief, two files. Play the recording.](railmoth/cover.png)](https://raw.githubusercontent.com/hee55e/kait-proof/master/railmoth/studio.mp4)

A designer changes the time on one export. The artwork still looks right. Can another agent spot the difference **without seeing the brief**?

**Hee Lee (이강희) · 30 December 2026** · Fictional Seoul show. The two downloads above are the correct pair.

### Follow the handoff

1. **Brief.** A KAIT creative agent named the act RAILMOTH and chose Acid ink for a late show in Seoul. [Its reply](brief.json) includes the concept. The Studio artwork is procedural, not an AI-generated illustration.
2. **Export.** I passed the three form fields to [the public Studio build](https://github.com/hee55e/kait-public/tree/1ca026f07dbcf077fc15e3d20cb6fe994974e50c) through [Playwright](replay.py). With Square enabled, the card produced a 1440 × 1800 poster and a 1440 × 1440 post. With Square disabled, it produced the same poster, byte for byte. [Screen](railmoth/studio.png) · [Sizes, hashes and reply previews](railmoth/run.json)
3. **Read the pixels.** I sent only the exported images to a separate KAIT agent. In a fresh session I paired the original poster with a [deliberately changed square](railmoth/control.png). The reader received neither the answer nor the source fields.

| Pair | Poster | Square | Reader output |
|---|---|---|---|
| Original | 23:30 | 23:30 | [Four matching fields](railmoth/readback.json) |
| Changed time | 23:30 | 23:50 | [Time differed by 20 minutes](railmoth/control-readback.json) |

The video combines a continuous browser recording with caption cards summarizing the agent replies. The JSON files contain the extracted answers, not signed logs. Two trials illustrate a workflow, not a reliability score. The browser card runs offline; it does not call a model. I coordinated the agents separately in KAIT. No Grok inference is claimed.

### Replay the browser step

In [Studio](https://hee55e.github.io/kait-public/), enter `RAILMOTH`, `SAT 16 JAN / SEOUL / 23:30`, choose Acid, leave frequency at 38, and run both. Download Square separately. Change only the time to `23:50` and run again to make the control.

```sh
git clone https://github.com/hee55e/kait-proof
git clone https://github.com/hee55e/kait-public
git -C kait-public checkout 1ca026f07dbcf077fc15e3d20cb6fe994974e50c
python -m pip install playwright pillow
python -m playwright install chromium
python kait-proof/replay.py kait-public output
```

The script compares the two poster exports within one run. Fonts and browser versions can change hashes across machines. It does not invoke the agents. [Grok request library](https://github.com/hee55e/grok-contract)

**한국어** · 공연 정보 하나로 두 규격의 이미지를 저장하고, 원본 정보를 받지 않은 다른 에이전트가 이미지에서 공연 정보를 읽었습니다. 비교용 정사각형의 시간만 20분 늦췄을 때 그 차이를 찾아냈습니다. 위 체험은 로그인 없이 실행되며, 에이전트 호출은 별도입니다.
