.PHONY: all inventory check latin

# Regenerate research/inventory.{sr,en}.md and glossary.md from the YAML sources.
all inventory:
	uv run --quiet tools/build_inventory.py

# Fail if a generated file is stale, a translation is behind its master, or transliteration broke.
check:
	uv run --quiet tools/build_inventory.py --check
	python3 tools/check_translations.py
	python3 tools/cyr2lat.py --check

# Write a Latin-script copy of every *.sr.md into build/ (gitignored).
latin:
	@find . -name '*.sr.md' -not -path './build/*' -not -path './.git/*' -not -path './.claude/*' | while read -r f; do \
	  out="build/$${f#./}"; out="$${out%.sr.md}.sr-Latn.md"; \
	  mkdir -p "$$(dirname "$$out")"; python3 tools/cyr2lat.py "$$f" -o "$$out"; echo "wrote $$out"; \
	done
