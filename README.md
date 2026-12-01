# Kaspi Pay — CI/CD pipeline (ПЗ №14)

Оқу мақсатындағы төлем симуляциясы: комиссия, валидация және әмиян логикасы.
Нақты банк API-ына қосылмайды.

## Pipeline
Git push → Build → Test (coverage ≥ 80%) және Static Analysis (flake8) → Quality Gate → Artifact → Notification

Есеп: [docs/ci-cd-report.md](docs/ci-cd-report.md)

Actions: https://github.com/ansatkerimbek05/kaspi-pay/actions

## Жергілікті іске қосу
```
pip install -r requirements.txt
pytest --cov=kaspi_pay --cov-fail-under=80
flake8 kaspi_pay tests
```
