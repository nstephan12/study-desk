# Infra Study Desk

A personal study tracker for a 16-week, 80-session plan to break into infrastructure, energy infrastructure and industrials investing: session check-offs, notes, flashcards, open questions, weekly reviews, Excel models and deal write-ups.

**Your data isn't stored in this repository.** The site saves everything to a private GitHub repository you choose (your "memory" repo) using a fine-grained token kept only in your browser. "Ask Claude" features use your own Anthropic API key, also kept only in your browser.

## Use it

Open the site, go to **Settings**, and enter your GitHub username, memory repo name and a fine-grained token with *Contents: Read and write* on that one repo.

## Edit it

The page is generated: edit `src/template.html`, then run `python3 build.py` to rebuild `index.html`. Syllabus content lives in `src/appdata.json`.
