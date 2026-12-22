# Machine learning notebooks

Use Python 3.12 and uv for the pinned CPU environment.

```sh
uv venv --python 3.12
uv pip install --torch-backend cpu -r requirements.txt
.venv/bin/jupyter lab
```

The notebooks may download datasets when run. To use another PyTorch backend, compile requirements.in with the appropriate backend for your platform.

Run `python notebook-cleanup.py example.ipynb` to fill missing widget state in notebook and cell metadata. The default output is `example_fixed.ipynb`. Use a second path to choose another destination. Run `python -m unittest` to check this utility.
