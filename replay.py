"""python replay.py ../kait-public OUTPUT [--film]  (Python 3.10+, Playwright, Pillow)."""
import hashlib, json, sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

source = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
out.mkdir(parents=True, exist_ok=True)
film = '--film' in sys.argv
brief = json.loads(Path(__file__).with_name('brief.json').read_text(encoding='utf8'))
report = {'app_sha256': hashlib.sha256((source/'app.js').read_bytes()).hexdigest()}
with sync_playwright() as w:
    browser = w.chromium.launch()
    report['chromium'] = browser.version
    size = dict(width=1440, height=900)
    video = dict(record_video_dir=str(out), record_video_size=size) if film else {}
    page = browser.new_page(viewport=size, offline=True, **video)
    page.set_default_timeout(5000)
    page.goto((source/'index.html').as_uri())
    frame = page.frame_locator('iframe')
    def el(name):
        return frame.locator('#' + name)
    def wait(ms):
        page.wait_for_timeout(ms if film else 100)
    def save(control, name, dimensions):
        with page.expect_download() as event:
            control.click()
        path = out / name
        event.value.save_as(path)
        with Image.open(path) as img:
            img.load()
            assert img.size == dimensions and img.format == 'PNG'
            report[name] = dict(size=img.size, sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    el('band').wait_for()
    wait(950)
    for field in ['band', 'show']:
        el(field).select_text()
        el(field).press_sequentially(brief[field], delay=78 if film else 0)
        wait(450)
    el('ink').select_option(label=brief['ink'])
    assert el('freq').input_value() == '38' and el('square').is_checked()
    wait(1400)
    save(el('save'), 'poster.png', (1440, 1800))
    wait(900)
    save(frame.get_by_text('Square ↓', exact=True), 'square.png', (1440, 1440))
    assert el('proof').locator('a').count() == 2
    el('send').click()
    page.wait_for_function('document.querySelector("output").textContent.includes("RAILMOTH")')
    report['preview'] = page.locator('output').inner_text()
    wait(2100)
    page.screenshot(path=str(out/'studio.png'))
    el('square').uncheck()
    wait(1200)
    save(el('save'), 'solo.png', (1440, 1800))
    assert el('proof').locator('a').count() == 1
    assert report['solo.png'] == report['poster.png']
    el('send').click()
    wait(1900)
    report['solo_preview'] = page.locator('output').inner_text()
    assert 'square' not in report['solo_preview'].lower()
    page.close()
    browser.close()
    if film:
        page.video.path().rename(out/'capture.webm')
(out/'run.json').write_text(json.dumps(report, indent=2, ensure_ascii=False)+'\n', encoding='utf8')
print(report)
