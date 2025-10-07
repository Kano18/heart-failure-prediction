# Heart Failure Prediction

Apply machine learning know to perform prediction and annotate results basing on given context

## Quickstart

```bash
# Create project from template
cookiecutter path/to/this/template

# cd into project
cd heart-failure-prediction

# Create env (optional) and install deps
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Launch Jupyter
jupyter lab
```

## Structure

```
heart-failure-prediction/
├── data/                      # put your datasets here (default: hf_dataset.csv)
├── notebooks/
│   └── heart-prediction.ipynb
├── src/heart-failure-prediction/
│   ├── __init__.py
│   └── utils.py
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Notes

- This starter targets **Jupyter notebooks** using **panel** stack (Panel/Plotly/Seaborn).
- Replace sample paths with your real dataset names (default is hf_dataset.csv).
