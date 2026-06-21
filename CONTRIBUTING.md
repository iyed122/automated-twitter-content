# Contributing

Thanks for your interest in improving this project! Contributions of all kinds
are welcome — bug fixes, new tools/agents, documentation, and ideas.

## Getting started

1. Fork the repository and clone your fork.
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add your own API keys.

## Making changes

- Create a feature branch: `git checkout -b feature/my-change`.
- Keep changes focused and write clear commit messages.
- Never commit secrets. The `.env` file is git-ignored — keep it that way.
- Test that `python main.py` still runs end-to-end before opening a PR.

## Submitting

Open a pull request describing **what** changed and **why**. Link any related
issues. A maintainer will review and merge.

## Ideas for contributions

- Add a scheduler (cron / GitHub Actions) for unattended posting.
- Add a human-in-the-loop approval step before tweets are published.
- Support additional platforms (LinkedIn, Threads, Bluesky).
- Add unit tests around the tools and tweet-parsing logic.
- Swap Google Trends for an alternative trends source for non-US niches.
