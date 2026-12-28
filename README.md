# Renaissance

Renaissance is a hub for self-study, seminar, writing, and public work on AI in 2027. The rooms are arranged so that each effort informs the next: six interconnected courses, mini courses opened by demand, areas of focus for writing online, an open paper seminar, a short reading list, notes, a showcase, and later rooms for problems, research, and experiments.

The personal curriculum is not copied here.

## Courses

1. Deep Learning and RL for AI
2. Math for AI
3. Verification, Neurosymbolics, and Formalization in AI
4. Systems for AI
5. Swarms, Mechanism Design, and Emergence
6. AI Safety and Interpretability

Each course has an overview and a week-one self-lecture of about 3 hours 30 minutes. Deep Learning and RL is the course in active study.

## Other rooms

- Mini courses: shorter sittings opened when study creates a need
- Areas: open explorations for writing online in 2027
- Seminar: open paper reading, beginning with the Atari deep RL paper
- Notes: lecture and seminar notes in one's own words
- Showcase: finished notes, essays, and later builds

## Run locally

```sh
python3 -m pip install -r requirements.txt
python3 scripts/build_site.py
python3 -m http.server 4173 --bind 127.0.0.1 --directory docs
```

Then open `http://127.0.0.1:4173/`.

## GitHub Pages

The site is static. `scripts/build_site.py` writes `docs/`. The Pages workflow rebuilds and deploys on push to `main`.

Markdown in `content/` is the source of truth. The design follows the live pracha.me system: warm paper, greens, Young Serif, Newsreader, and Figtree.
