# Is AI in every job posting now?

Interactive view of how often job postings mention AI in nine countries, 2019 to today.
Press play to watch the ranking change, or tap countries to compare them.

```bash
python build.py                       # rebuilds index.html from data/AI_posting.csv
python -m unittest discover -s tests
```

To publish: GitHub repo **Settings → Pages → Deploy from a branch → main / root**.

To refresh: replace `data/AI_posting.csv` with the newest file from the source and rebuild.

**Data:** [Indeed Hiring Lab AI Tracker](https://github.com/hiring-lab/ai-tracker), licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Sampled weekly here. "AI" covers machine
learning and data science keywords, not only generative AI.
