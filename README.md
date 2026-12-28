# Renaissance

Renaissance is a focused spine for learning and building AI in 2027. It holds five core courses, a short reading list, notes from self-lectures, and later rooms for problems, research, and experiments.

The personal curriculum is not copied here.

## Courses

1. Deep Learning and RL for AI
2. Math for AI
3. Verification and Formalization in AI
4. Systems for AI
5. Interaction, Incentives, and Emergence

Each course has an overview and a week-one self-lecture of about 3 hours 30 minutes. Deep Learning and RL is the course in active study.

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
