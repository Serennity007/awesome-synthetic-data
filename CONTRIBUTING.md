# Contributing

One tool, dataset or paper per pull request. State what data type it generates or curates, whether it needs a teacher model, and what provenance or license metadata it keeps. Prefer projects with reproducible pipelines and honest limitations over marketing claims. Edit `data/catalog.json`, then run:

```bash
python scripts/build.py
python scripts/build.py --check
python -m unittest discover -s tests -v
```

`README.md` and `README.zh-CN.md` are generated; do not edit them by hand.
