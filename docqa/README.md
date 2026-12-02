# DocQA

Document Q&A service with citations. Week 1: API skeleton, database schema,
Docker Compose, and tests.

## Run with Docker (full stack)

    cp .env.example .env
    docker compose up --build

Then open http://localhost:8000/docs for interactive API docs.

## Run tests (no Docker needed)

    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements-dev.txt
    pytest

## Git workflow (practice this from day one)

    git init && git add . && git commit -m "Initial scaffold"
    # create an empty repo on GitHub, then:
    git remote add origin <your-repo-url>
    git branch -M main && git push -u origin main

For every change after that:

    git switch -c feature/short-description
    # edit code, run pytest
    git add -p                 # stage deliberately, review your own diff
    git commit -m "Add X"      # one logical change per commit
    git push -u origin feature/short-description
    # open a Pull Request on GitHub, read your own diff, then merge
    git switch main && git pull
