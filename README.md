# Shreya Jadhav's portfolio

A static portfolio for UI/UX design and user research. The intended site address is [shreyajadhav1510.github.io](https://shreyajadhav1510.github.io/).

## Local preview

From the repository root, run `python -m http.server 8765 --bind 127.0.0.1` and open [localhost:8765](http://127.0.0.1:8765/).

Run `python scripts/check_site.py` to check local links, images, and anchor targets.

## Adding a project

1. Add the project page in `projects/` and its images in `assets/`.
2. Add its card to `index.html` and update next-project links as needed.
3. Open a pull request. GitHub Actions checks the site, then deploys it when the changes reach `main`.

For first-time setup, go to **Settings > Pages** and choose **GitHub Actions** as the source. A push to `main` or a manual run of **Portfolio CI and Pages** publishes the site.
