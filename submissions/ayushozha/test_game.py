"""Run with Python, Playwright and a local Chromium installation."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

url = os.getenv('RAILBIRD_URL') or Path(__file__).with_name('index.html').resolve().as_uri()
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('console', lambda m: errors.append(m.text) if m.type in ('warning','error') else None)
    page.goto(url)
    assert 'Railbird' in page.title()
    assert page.locator('img').evaluate('el=>el.naturalWidth') > 1000
    assert page.get_by_text('Plan the crossing').is_visible()
    for w,h in [(320,680),(390,844),(768,1024),(1280,720),(1487,1058)]:
        page.set_viewport_size({'width': w, 'height': h})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), w
        assert page.locator('.ride').evaluate_all('buttons=>buttons.every(b=>b.scrollWidth<=b.clientWidth+1)'), w
        if 'RAILBIRD_SHOTS' in os.environ:
            page.screenshot(path=str(Path(os.environ['RAILBIRD_SHOTS'])/f'crossing-{w}.png'),full_page=True)
        page.click('#rules')
        assert page.locator('dialog').is_visible()
        page.keyboard.press('Escape')
        assert not page.locator('dialog').is_visible()
        page.locator('.ride').nth(0).click()
        assert page.locator('#carbon b').inner_text() == '32.05 kg'
        page.click('#reset')
    for expected,solution in [(4,[1,0,0,1]),(2,[0,2,0,1]),(1,[2,0,1,1])]:
        count = page.evaluate("""() => {
          const [km,times,mt,mg] = schedules[round];
          let wins = 0;
          for(let n=0;n<81;n++){
            document.querySelector('#reset').click();
            let minutes=0, emissions=0;
            [...n.toString(3).padStart(4,'0')].forEach((mode,i)=>{
              document.querySelectorAll('.ride')[mode].click();
              emissions+=km[i]*[26,30,164][mode];
              minutes+=times[i][mode];
            });
            const success = !document.querySelector('#next').hidden;
            if(success !== (minutes<=mt && emissions<=mg)) throw Error('Wrong outcome '+n);
            if(success) wins++;
          }
          return wins;
        }""")
        assert count == expected
        assert page.get_by_text('Try a swap').is_visible()
        for i,mode in enumerate(solution):
            page.locator('.leg').nth(i).click()
            page.locator('.ride').nth(mode).click()
        assert page.get_by_text('Made it!').is_visible()
        if expected == 4:
            assert '79.99 kg' in page.locator('#hint').inner_text()
        page.click('#next')
    assert 'Route 1/3' in page.locator('#hint').inner_text()
    assert not errors, errors
    browser.close()
    print('PASS: 5 sizes, 243 itineraries, replan, modal, restart, replay and no browser errors.')
