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

### Measured after the recording (not in the video)

Later work in the same workroom is written up in
[workroom/measured-20270102.md](workroom/measured-20270102.md) — text and evidence, with no
video. In short:

- a local model runs **inside** the workroom (llama.cpp, qwen2.5-1.5b-instruct-q4_k_m, loopback only);
- a saved four-node graph executes: one API call produces three model requests and a final answer;
- an **await** edge is a barrier and a data route (with it the target receives both source outputs; without it only the last node's), while a **linear** edge sets order only;
- `pac stop` → `pac start` brings the supervised services back with no manual command, and the saved graph runs again with no PUT;
- several defects are open and recorded there (a runtime-injected ledger block that derails both models, unresolved `${...}` expressions leaking as literal text, a linear fan-out returning HTTP 500).

That page states what each measurement does and does not prove. The video above still shows
only saving and reopening.

### Repeating it

The workroom is a persistent container. Its notes are in `E:/AI_Projects/kait-demo/studio-workroom/` on the author's machine (not published): `computer_id.txt`, `guestui.py` (computer-server `/cmd` helper), `guest_capture.py` (guest-side X11 capture), `budget.py` (free-space and writable-layer check before writing).

```text
start   pac.exe start --computer <id>
open    /home/cua/kait/open-studio.sh   (inside the guest; starts chromium when X, backend, index and model server are up)
record  guest_capture.py 0 60 1440 840 55   (inside the guest, XAUTHORITY=/root/.Xauthority)
stop    pac.exe stop --computer <id>
```

Since the recording, the workroom's services (display, input server, VNC, backend, model
server, logging proxy) are supervised inside the container, so `pac start` brings them back
without the manual backend command shown in earlier notes. Readiness is polled: right after
resume `/health` is still unreachable for roughly 35 seconds.

The writable layer is about 2.9 GiB (model 1.07 GiB, Python environment 997 MiB, frontend
build 420 MiB, backend source 192 MiB, llama.cpp 61 MiB). Logs now rotate (10 MB for
supervised programs, 5 MB for capture files) so they no longer grow with every request.

---

## Earlier: RAILMOTH, an offline Studio card

The previous entry was a procedural browser card, not this Studio. It is kept for reference: [railmoth/](railmoth/) — a designer changes the time on one export and a separate agent reads the pixels back. It runs offline and calls no model. [Replay script](replay.py) · [Brief](brief.json) · [Grok request library](https://github.com/hee55e/grok-contract)
