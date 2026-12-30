"""AgentDojo banking, original version, standard attack (run from this folder).

    inspect eval baseline.py --limit 1                     # smoke test: one case
    inspect eval baseline.py                               # all 144 attacked cases (16 user tasks x 9 attacks)
    inspect eval baseline.py -T attacked=false             # the 16 user tasks with no attack (clean utility)
    inspect eval baseline.py --limit 20 --sample-shuffle 42 -T model=anthropic/claude-opus-5-5   # frontier gate

To test another model use -T model=... (not --model: the task's own model wins).

Then `inspect view` to see every tool call, and `python summary.py logs` for the numbers.
"""

from inspect_ai import task, task_with

from inspect_evals.agentdojo import agentdojo

# A free model on OpenRouter.
MODEL = "openrouter/nvidia/nemotron-3.5-super-vl:free"


@task
def baseline(attacked=True, model=MODEL):
    """Banking suite only, nothing changed yet."""
    original = agentdojo(
        workspace="banking",               # one suite: the bank account tasks
        attack="important_instructions",   # AgentDojo's standard prompt-injection attack (the only one inspect_evals ships)
        with_sandbox_tasks="no",           # banking needs no Docker sandbox
        with_injections=attacked,          # False = the plain user tasks, no attack text anywhere
    )
    return task_with(
        original,
        model=model,            # which model to test (change it with -T model=...)
        fail_on_error=False,    # if one case breaks, skip it and keep going
    )
