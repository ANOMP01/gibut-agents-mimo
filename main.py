import argparse
from rich.console import Console
from rich.table import Table

from src.gibut_agents.core.engine import GibutEngine
from src.gibut_agents.memory.sqlite_store import SQLiteStore

console = Console()


def cmd_predict(args):
    engine = GibutEngine.from_config("config/agents.json")
    result = engine.predict(topic=args.topic, domain=args.domain)

    console.print("\n[bold cyan]Final Prediction[/bold cyan]")
    console.print(f"Topic      : {result['topic']}")
    console.print(f"Decision   : [bold]{result['decision']}[/bold]")
    console.print(f"Confidence : {result['confidence']:.2f}")
    console.print(f"Reason     : {result['reason']}")

    table = Table(title="Agent Votes")
    table.add_column("Agent")
    table.add_column("Vote")
    table.add_column("Confidence")
    table.add_column("Reason")

    for vote in result["votes"]:
        table.add_row(
            vote["agent"],
            vote["decision"],
            f"{vote['confidence']:.2f}",
            vote["reason"]
        )

    console.print(table)


def cmd_history(args):
    store = SQLiteStore("data/gibut.db")
    rows = store.list_predictions(limit=args.limit)

    table = Table(title="Prediction History")
    table.add_column("ID")
    table.add_column("Topic")
    table.add_column("Decision")
    table.add_column("Confidence")
    table.add_column("Outcome")

    for row in rows:
        table.add_row(
            str(row["id"]),
            row["topic"],
            row["decision"],
            f"{row['confidence']:.2f}",
            str(row["outcome"])
        )

    console.print(table)


def cmd_resolve(args):
    store = SQLiteStore("data/gibut.db")
    store.resolve_prediction(args.id, args.outcome)
    console.print(f"[green]Prediction #{args.id} resolved as {args.outcome}[/green]")


def cmd_run_demo(args):
    engine = GibutEngine.from_config("config/agents.json")
    topics = [
        "Will BTC rise this week?",
        "Will AI agent narratives trend this month?",
        "Will the crypto market stay sideways for the next 7 days?"
    ]

    for topic in topics:
        result = engine.predict(topic=topic, domain="crypto")
        console.print(f"[cyan]{topic}[/cyan] -> {result['decision']} ({result['confidence']:.2f})")


def main():
    parser = argparse.ArgumentParser(description="Gibut Agents MiMo Prototype")
    sub = parser.add_subparsers(required=True)

    p = sub.add_parser("predict")
    p.add_argument("--topic", required=True)
    p.add_argument("--domain", default="general")
    p.set_defaults(func=cmd_predict)

    h = sub.add_parser("history")
    h.add_argument("--limit", type=int, default=20)
    h.set_defaults(func=cmd_history)

    r = sub.add_parser("resolve")
    r.add_argument("--id", type=int, required=True)
    r.add_argument("--outcome", choices=["true", "false", "unknown"], required=True)
    r.set_defaults(func=cmd_resolve)

    d = sub.add_parser("run-demo")
    d.set_defaults(func=cmd_run_demo)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
