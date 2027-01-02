# KAIT Studio — recorded in an independent workroom

**[Watch the 29-second recording](https://raw.githubusercontent.com/hee55e/kait-proof/master/workroom/studio-workroom.mp4)** · [Screens](workroom/) · [Run record](workroom/run.json)

[![KAIT Studio opened in an isolated Linux workroom](workroom/01-start.jpg)](https://raw.githubusercontent.com/hee55e/kait-proof/master/workroom/studio-workroom.mp4)

A Linux workroom was started as an isolated container (its own display, dedicated network, no host mounts). Inside it the current KAIT Studio frontend was served by the current KAIT backend on a fresh, empty SQLite database. The recording is the guest screen, captured inside the guest while the guest was operated through its own computer-server.

**Hee Lee (이강희) · 2 January 2027**

### What the recording shows

1. **Sign in.** A disposable local account is typed into the Studio sign-in form.
2. **Create.** *Create New AI* → name `Workroom Scout` → Save. The AI Explorer then lists one instance.
3. **Build.** An **LLM Node** is placed on the canvas and saved.
4. **Move and save.** The node is dragged, then the Output node is dragged; **Save** is pressed after each move.
5. **Reopen.** The page is reloaded and the graph comes back from the database with both nodes in their saved positions.

The database was read after each step. After the final save it held one `ai_instances` row (`ff93d3c0-681b-403a-a7b3-dca59972c8df`) whose `cognitive_pipeline` contained two nodes — `llm_node` at (137, 240) and `output_node` at (244, 473) — and zero edges. The same graph was on screen after a full browser restart as well. [run.json](workroom/run.json) lists the steps, timestamps and file hashes.

### What it does not show

- **No model was called.** No LLM provider is connected in this workroom, so the LLM node carries a warning badge. This is graph editing, saving and reopening — not inference.
- **Two nodes, no edges.** A drag from the node port opened the node panel instead of connecting. The graph is not a working pipeline.
- **One run, one fresh database.** It is a recording of a single session, not a reliability measurement.

### Repeating it

The workroom is a persistent container. Its notes are in `E:/AI_Projects/kait-demo/studio-workroom/` on the author's machine (not published): `computer_id.txt`, `guestui.py` (computer-server `/cmd` helper), `guest_capture.py` (guest-side X11 capture), `budget.py` (free-space and writable-layer check before writing).

```text
start   pac.exe start --computer <id>
backend docker exec <container> bash -lc "cd /home/cua/kait && source env.sh && nohup .venv/bin/python -m kait_os_main.run --profile client_local --port 17801 &"
open    DISPLAY=:1 chromium --app=http://127.0.0.1:17801/index.html
record  guest_capture.py 0 60 1440 840 55   (inside the guest, XAUTHORITY=/root/.Xauthority)
stop    pac.exe stop --computer <id>
```

The writable layer is about 1.9 GiB (Python environment 1.3 GiB, frontend build 420 MiB, backend source 225 MiB). Cleanup used: pip cache and `__pycache__` removed; the workspace is stopped when not in use.

---

## Earlier: RAILMOTH, an offline Studio card

The previous entry was a procedural browser card, not this Studio. It is kept for reference: [railmoth/](railmoth/) — a designer changes the time on one export and a separate agent reads the pixels back. It runs offline and calls no model. [Replay script](replay.py) · [Brief](brief.json) · [Grok request library](https://github.com/hee55e/grok-contract)
