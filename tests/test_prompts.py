from pathlib import Path


def test_prompts_exist_and_nonempty():
    root = Path(__file__).resolve().parents[1]
    for rel in [
        "prompts/tasks/claims.jinja2",
        "prompts/tasks/plaintiff_arguments.jinja2",
        "prompts/tasks/defendant_arguments.jinja2",
        "prompts/tasks/evaluation_of_evidence.jinja2",
        "prompts/tasks/intermediate_conclusions.jinja2",
        "prompts/tasks/applicable_laws.jinja2",
        "prompts/tasks/judgment_summary.jinja2",
        "prompts/judge/system_prompt.txt",
        "prompts/judge/evaluation_rubric.md",
    ]:
        path = root / rel
        assert path.is_file(), f"{rel} does not exist"
        assert path.read_text(encoding="utf-8").strip(), f"{rel} is empty"
