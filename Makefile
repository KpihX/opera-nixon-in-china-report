SHELL := /bin/zsh

.PHONY: help check build push

help:  ## Show this help
	@grep -E '^[a-z-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-10s %s\n", $$1, $$2}'

check:  ## Dash gate + banned-Unicode gate (both must pass before build)
	sh scripts/check-dashes.sh
	uv run python scripts/check-banned.py

build: check  ## Build (runs dashes check first) → build/main.pdf
	latexmk -pdf -f -interaction=nonstopmode -output-directory=build main.tex || true

push:  ## Push to remotes (GitLab first, then GitHub)
	git push gitlab main
	git push github main
