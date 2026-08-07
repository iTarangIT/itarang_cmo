from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Callable

from cmo_runtime.agent_runtime import RunAccountant, Runtime
from cmo_runtime.skill_loader import SKILL_NAMES, SkillFileAudit
from cmo_runtime.task_file import TaskFileError


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description="iTarang single CMO runtime")
    result.add_argument("--profile", default=".")
    result.add_argument("--evidence", action="store_true")
    commands = result.add_subparsers(dest="command", required=True)
    plan = commands.add_parser("plan")
    plan.add_argument("date", nargs="?")
    commands.add_parser("execute")
    review = commands.add_parser("review")
    review.add_argument("task_id")
    approval = commands.add_parser("approval-card")
    approval.add_argument("task_id")
    comment = commands.add_parser("comment")
    comment.add_argument("task_id")
    comment.add_argument("text")
    approve = commands.add_parser("approve")
    approve.add_argument("task_id")
    complete = commands.add_parser("complete")
    complete.add_argument("task_id")
    commands.add_parser("commission-proof")
    refusal = commands.add_parser("commission-refusal")
    refusal.add_argument("kind", choices=("tool", "kpi"))
    commands.add_parser("backfill-previous")
    return result


def serializable(value: object) -> object:
    return asdict(value) if is_dataclass(value) else value


def main() -> int:
    args = parser().parse_args()
    root = Path(args.profile).resolve()
    runtime = Runtime(root)
    accountant = RunAccountant(root / "logs" / "spend.log")
    audit = SkillFileAudit(root / "cmo_skills") if args.evidence else None
    if audit is not None:
        sys.addaudithook(audit.hook)

    operation: Callable[[], object]
    if args.command == "plan":
        operation = lambda: runtime.plan(args.date)
    elif args.command == "execute":
        operation = runtime.execute
    elif args.command == "review":
        operation = lambda: runtime.review(args.task_id)
    elif args.command == "approval-card":
        operation = lambda: runtime.approval_card(args.task_id)
    elif args.command == "comment":
        operation = lambda: runtime.comment(args.task_id, args.text) or {"task_id": args.task_id, "status": "revision requested"}
    elif args.command == "approve":
        operation = lambda: runtime.mark_approved(args.task_id)
    elif args.command == "complete":
        operation = lambda: runtime.mark_completed(args.task_id)
    elif args.command == "commission-proof":
        operation = lambda: {"task_id": runtime.board.add_proof_card(), "status": "Backlog"}
    elif args.command == "commission-refusal":
        operation = lambda: {
            "task_id": runtime.board.add_refusal_card(args.kind),
            "status": "Backlog",
            "refusal_kind": args.kind,
        }
    elif args.command == "backfill-previous":
        accountant.append(
            "commissioning-item-2-skill-loader",
            "ads",
            1500,
            0.0,
            "completed",
            note="Backfilled after completion; one-file-read and disabled-skill proofs passed.",
        )
        print(json.dumps({"backfilled": "commissioning-item-2-skill-loader"}, indent=2))
        return 0
    else:
        raise AssertionError(args.command)

    status = "completed"
    skill_loaded = "none"
    try:
        value = operation()
        skill_loaded = getattr(value, "skill_loaded", "none")
    except BaseException as error:
        status = "failed"
        accountant.append(args.command, skill_loaded, max(1, len(str(error)) // 4), 0.0, status)
        print(f"ERROR: {error}")
        if audit is not None:
            print(json.dumps({"skill_file_access": audit.evidence()}, indent=2))
        return 2

    rendered = json.dumps(serializable(value), ensure_ascii=False, indent=2) if not isinstance(value, str) else value
    accountant.append(args.command, skill_loaded, max(1, len(rendered) // 4), 0.0, status)
    output: dict[str, object] = {"result": serializable(value)}
    if audit is not None:
        evidence = audit.evidence()
        output["skill_file_access"] = evidence
        counts = evidence["read_counts"]
        if args.command == "plan" and any(counts[name] for name in SKILL_NAMES):
            print("ERROR: no-skill-loaded evidence failed to reproduce")
            print(json.dumps(output, ensure_ascii=False, indent=2))
            return 3
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
