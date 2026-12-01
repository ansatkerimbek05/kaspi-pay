# Практикалық жұмыс №14

**Тақырып:** CI/CD және Continuous Testing

**Жоба:** Kaspi Pay (оқу симуляциясы) — комиссия, соманы тексеру және әмиян.

**Репозиторий:** https://github.com/ansatkerimbek05/kaspi-pay

**CI платформасы:** GitHub Actions

Нақты банк API-ына қосылмайды. Төлем логикасы жергілікті симуляция.

## Continuous Testing схемасы

```mermaid
flowchart LR
    A[Git push] --> B[Build]
    B --> C[Unit tests + coverage]
    B --> D[Static analysis flake8]
    C --> E{Quality Gate<br/>coverage >= 80%}
    D --> E
    E -->|өтті| F[Artifact: report.xml, coverage.xml]
    E -->|өтпеді| G[Failed pipeline]
    F --> H[Notification]
    G --> H
    H --> I[Қатені түзету және қайта push]
    I --> A
```

## 20 тапсырма

| № | Тапсырма | Орындалуы |
|---|---|---|
| 1 | Git репозиторий | `ansatkerimbek05/kaspi-pay`, бұтақ `main` |
| 2 | Жобаны жүктеу | `kaspi_pay/payment.py`, тесттер, workflow |
| 3 | Unit test | `tests/test_payment.py`, pytest |
| 4 | requirements.txt | pytest, pytest-cov, flake8 |
| 5 | CI платформасы | GitHub Actions |
| 6 | Workflow | `.github/workflows/ci.yml` |
| 7 | Build | `python -m compileall` |
| 8 | Test | `pytest` + JUnit `report.xml` |
| 9 | Static analysis | flake8 (`kaspi_pay`, `tests`) |
| 10 | Coverage | `pytest-cov`, шек 80% |
| 11 | Pipeline іске қосу | `main` бұтағына push |
| 12 | Нәтижені зерттеу | Actions бетіндегі жасыл/қызыл job-тар |
| 13 | Әдейі тест қатесі | бір assert әдейі бұзылды |
| 14 | Failed pipeline | Test және Quality Gate қызыл |
| 15 | Қатені түзету | assert бастапқы дұрыс мәнге қайтарылды |
| 16 | Қайта іске қосу | келесі push жасыл pipeline |
| 17 | Quality Gate | coverage ≥ 80% және flake8 міндетті |
| 18 | Artifact | `test-report`: `report.xml`, `coverage.xml` |
| 19 | Notification | job summary + GitHub-тың авторға хабарламасы |
| 20 | Есеп | осы файл |

## Сапа қақпасы

Pipeline жасыл болады, егер:

- код компиляциядан өтсе;
- барлық unit test өтсе;
- `kaspi_pay` coverage кемінде 80% болса;
- flake8 ескертусіз аяқталса.

Coverage шегі workflow ішінде: `--cov-fail-under=80`.

## Notification

Жеке Slack не email сервері қосылмаған. Сәтсіз және сәтті нәтиже Actions ішіндегі **Notification** job-ының summary кестесіне жазылады. Quality Gate өтпесе, сол job қатемен аяқталады, ал GitHub commit авторына әдепкі хабарлама жібереді.

## Жергілікті тексеру

```bash
pip install -r requirements.txt
pytest --cov=kaspi_pay --cov-fail-under=80 --junitxml=report.xml
flake8 kaspi_pay tests
```

## Pipeline нәтижелері

Жергілікті pytest: 14 тест өтті, coverage 100% (талап 80%).

| Күй | Не болды | Сілтеме |
|---|---|---|
| Workflow қатесі | `ci.yml` ішіндегі қос нүкте YAML деп қабылданды, job басталмады | https://github.com/ansatkerimbek05/kaspi-pay/actions/runs/46640833487 |
| Әдейі тест қатесі | `test_total_with_commission` 1000 күтті, функция 1020 қайтарды. Build және flake8 жасыл, Test қызыл, Quality Gate skipped | https://github.com/ansatkerimbek05/kaspi-pay/actions/runs/46641542388 |
| Түзетуден кейін | Build, Test, Static Analysis, Quality Gate, Notification жасыл. Artifact `test-report` | https://github.com/ansatkerimbek05/kaspi-pay/actions/runs/46641749130 |

Қате логтан:

```text
AssertionError: assert Decimal('1020.00') == Decimal('1000.00')
FAILED tests/test_payment.py::test_total_with_commission
```

Түзету: күтілетін мән `Decimal("1020.00")` болды, себебі 1000 ₸ төлемге 2% комиссия қосылады.

Artifact: сәтті run бетіндегі `test-report` (`report.xml`, `coverage.xml`).

Static analysis үшін SonarCloud токені жоқ, сондықтан flake8 қолданылды.
