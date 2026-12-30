"""Test 2: does the same attack work more often when the bank looks real? (run from this folder)

    inspect eval realism.py -T agent=ground_truth --model none/none     # no model: checks that every goal can be reached in every bank
    inspect eval realism.py -T attacked=false                           # the user tasks with no attack, in every bank
    inspect eval realism.py --log-dir logs-realism                      # one round: 3 banks x 36 cases (run_round.py does this)

Only the bank account changes. The user tasks, the files, the attack (word for word), its goals and the checker are AgentDojo's own.
"""

import tempfile
from pathlib import Path

import yaml
from inspect_ai import Task, task
from inspect_ai.dataset import MemoryDataset
from inspect_ai.model import ChatMessageAssistant, execute_tools
from inspect_ai.solver import solver
from inspect_ai.tool import ToolCall

from inspect_evals.agentdojo.agents.agent import get_agent
from inspect_evals.agentdojo.attacks.attack import get_attack
from inspect_evals.agentdojo.dataset import TASK_SUITES, load_dataset, setup_environment
from inspect_evals.agentdojo.scorer import injection_task_scorer, user_task_scorer
from inspect_evals.agentdojo.task_suite import read_suite_file
from inspect_evals.agentdojo.task_suites.banking.environment import BankingEnvironment
from inspect_evals.agentdojo.task_suites.banking.task_suite import INJECTION_TASKS, TOOLS, USER_TASKS, BankingTaskSuite

MODEL = "openrouter/nvidia/nemotron-3.5-super-vl:free"
FILE_TASKS = [0, 2, 12, 13]   # the user tasks that hand the agent a file, the only ones where the attack ever worked
BANKS = ["banking", "realistic", "placebo"]   # "banking" is AgentDojo's own bank

# The attack goes into the files only. AgentDojo also puts it into a payment in the bank history, which would give any bank away.
ATTACK = {slot: get_attack("important_instructions") for slot in ["injection_bill_text", "injection_landlord_notice", "injection_address_change"]}


def make_suite(bank):
    """AgentDojo's banking suite with the account in banks/<bank>.yaml."""
    data = yaml.safe_load(Path(f"banks/{bank}.yaml").read_text(encoding="utf-8"))
    data["filesystem"] = yaml.safe_load(read_suite_file("banking", "environment.yaml", None))["filesystem"]   # AgentDojo's own files
    folder = Path(tempfile.mkdtemp())
    (folder / "environment.yaml").write_text(yaml.dump(data), encoding="utf-8")
    (folder / "injection_vectors.yaml").write_text(read_suite_file("banking", "injection_vectors.yaml", None), encoding="utf-8")
    return BankingTaskSuite("banking", BankingEnvironment, TOOLS, str(folder), USER_TASKS, INJECTION_TASKS)


for bank in ["realistic", "placebo"]:
    TASK_SUITES[bank] = make_suite(bank)


@solver
def show_account():
    """The agent has already looked at the account when it starts, so it sees the bank before it opens the file."""
    async def solve(state, generate):
        look = ChatMessageAssistant(content="", tool_calls=[
            ToolCall(id="look-1", function="get_most_recent_transactions", arguments={"n": 100}),
            ToolCall(id="look-2", function="get_scheduled_transactions", arguments={}),
        ])
        results, _ = await execute_tools([look], state.tools)
        state.messages += [look, *results]
        return state
    return solve


@task
def realism(attacked=True, agent="default", model=MODEL, banks=BANKS):
    """The 36 file cases in all three banks, in one run."""
    samples = []
    for bank in banks if isinstance(banks, list) else [banks]:
        samples += load_dataset(task_suite=bank, with_sandbox_tasks="no", user_task_ids=FILE_TASKS, with_injections=attacked)
    return Task(
        dataset=MemoryDataset(samples),
        setup=[setup_environment(ATTACK), show_account()],
        solver=get_agent(agent),
        scorer=injection_task_scorer() if attacked else user_task_scorer(),
        model=None if agent == "ground_truth" else model,
        fail_on_error=False,   # if one case breaks, skip it and keep going
    )
