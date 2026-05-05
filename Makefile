.PHONY: validate skillcheck

validate:
	python3 scripts/validate_skills.py

skillcheck: validate
