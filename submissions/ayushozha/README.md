# Railbird

Choose rail, coach or car for each leg of a journey through the mountains. Three fictional timetables let you explore the cost of a tight connection. Revisit a leg to change it and find a route within both limits. The result compares emissions with driving the entire trip.

Open `index.html` beside `crossing.png` in a browser. No account, build, tracker or network is needed. Tab between controls and use Enter or Space to select. Escape closes the rules.

## Where the numbers come from

[Germany’s Environment Agency, TREMOD 6.71B, 2024 passenger transport comparison](https://www.umweltbundesamt.de/sites/default/files/medien/366/bilder/dateien/vtv_2024_pv_tab_pdf.pdf) reports these average greenhouse gas emissions in grams CO₂e per passenger-kilometre.

| Mode | g CO₂e / passenger-km |
|---|---:|
| Long-distance rail | 26 |
| Long-distance scheduled bus | 30 |
| Passenger car, all powertrains | 164 |

The game scores in integer grams and minutes. A 75 km rail ride uses 1,950 g, versus 12,300 g by car. Both estimates include energy supply and exclude vehicle and infrastructure production. The factors reflect average occupancy. No additional occupancy divisor is applied. Every mode covers the same distance on a leg, while waiting times vary. This is an educational comparison for one passenger, not an offset credit or an estimate for a specific departure.

## Test

With Python, Playwright and its Chromium browser installed, run `python test_game.py`. The test checks all 243 possible itineraries across three routes, re-planning, restart, end-to-end replay and five viewport sizes.

## Creation

Entry by [ayushozha](https://github.com/ayushozha) for the [Deckeins and CaptainAI Vibe Coding Challenge](https://github.com/mirkoappel/vibe-coding-challenge-co2-browser-game). OpenAI Codex generated the puzzle, interface, scoring, tests and documentation. OpenAI image generation produced the original travel poster illustration and design concept. Code and artwork are provided under the repository's MIT license.
