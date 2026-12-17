# Zapadmor

Work-study engineering student. I'm interested in systems where reliability
comes first: sensor-based perception, reproducible and tested software pipelines.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/terminal-dark.svg">
  <img alt="zapadmor@lab: engineering student, work-study; sensor perception, GNSS positioning, data pipelines; Python, NumPy, SQL, Docker, GitHub Actions; automated tests, CI, pinned dependencies, reproducible builds." src="assets/terminal-light.svg" width="100%">
</picture>

## Areas

- Perception: camera model, semantic segmentation, object detection, Lidar point clouds
- Positioning: GNSS (pseudoranges, least squares)
- Data: Python, SQL, ingestion pipelines
- Engineering: automated tests, continuous integration, containers

## Public project

### [DynaStasis](https://github.com/Zapadmor/DynaStasis)

Personal weekly dashboard, local and account-free. It aggregates optional data
sources (sport, screen time, finances) into a SQLite database and derives a
configurable score from them.

What the repository lets you verify:

- Fault isolation: each source syncs in its own process, with a hard timeout;
  a failing source is logged and does not stop the others.
- Traceability: JSON logs, per-source status in the interface, numbered
  database migrations.
- Quality: 223 tests, lint and format (ruff), dead-code detection (vulture),
  locked dependencies, all run in CI.
- Delivery: multi-stage Docker image, non-root user, HEALTHCHECK, Trivy scan in
  CI; reproducible one-command demo with fictitious data.

Limits: personal single-user tool, not certified; CI-enforced coverage
threshold of 60 %.

Stack: Python 3.12, Streamlit, SQLite, Docker, GitHub Actions.

## Recently pushed

<!-- recent_pushes starts -->

- [gaze-detection-presentation](https://github.com/Zapadmor/gaze-detection-presentation) · Driver gaze from a low-cost RGB camera recalibrated against a Smart Eye eye tracker:… · 2026-12-17
- [DynaStasis](https://github.com/Zapadmor/DynaStasis) · Tableau de bord hebdomadaire personnel, local et sans compte (Streamlit, SQLite, Docker). · 2026-12-16
- [perception-numpy](https://github.com/Zapadmor/perception-numpy) · Briques de perception et de positionnement implémentées avec NumPy. · 2026-10-31

<!-- recent_pushes ends -->

## Non-public work

Part of my work, industrial and academic, is subject to confidentiality
obligations and is not published here.

## Contact

zapadmor.research@proton.me

loudiern.tharon@winnovemed.com
