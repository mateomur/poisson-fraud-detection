# Poisson Distribution — Fraud Detection

Visual companion to [LinkedIn Post #4](https://www.linkedin.com/in/mateomur/) in my series on revisiting statistics fundamentals.

## What this shows

Two-panel visualization exploring the Poisson distribution through a fraud detection lens:

**Panel 1 — The distribution**
![Panel 1](post4_panel1.png)

**Panel 2 — What happens when λ grows**
![Panel 2](post4_panel2.png)

## Key concept

Poisson models the number of events occurring over a fixed time interval at a known average rate. In fraud detection, λ is your baseline — and the tail is where the real risk hides.

## Run it

```bash
pip install -r requirements.txt
python poisson_post.py
```

PNGs are saved in the same directory where you run the script.

## Color palette

| Role | Hex |
|---|---|
| Main bars | `#457b9d` |
| Tail / risk | `#e63946` |
| Navy (text) | `#1d3557` |
| Lilac (λ line) | `#cdb4db` |
| Sky (λ=6) | `#a2d2ff` |

## Series

| Post | Topic | Repo |
|---|---|---|
| 1 | LLN vs CLT | [lln-vs-clt-simulation](https://github.com/mateomur/lln-vs-clt-simulation) |
| 2 | Sampling with/without replacement | [sampling-replacement](https://github.com/mateomur/sampling-replacement) |
| 3 | Quartiles, IQR & Outlier Detection | [iqr-outlier-detection](https://github.com/mateomur/iqr-outlier-detection) |
| 4 | Poisson Distribution — Fraud Detection | this repo |