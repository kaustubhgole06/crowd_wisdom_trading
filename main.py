from tools.polymarket_tools import get_top_markets
from agents.niche_mapper_agent import map_markets_to_niches
from rag.vector_store import save_markets, search_database
from agents.chat_agent import chat
from agents.learning_loop import get_best_niches
from rich.console import Console

console = Console()

def run_pipeline():
    console.print("\n[bold cyan]== Crowd Wisdom Trading ==[/bold cyan]\n")

    # Step 1: Fetch markets
    console.print("[bold]Step 1:[/bold] Fetching live Polymarket markets...")
    markets = get_top_markets(limit=20)
    console.print(f"Found {len(markets)} markets\n")

    # Step 2: Map to niches
    console.print("[bold]Step 2:[/bold] Categorizing markets by niche...")
    niches = map_markets_to_niches(markets)
    console.print("Done\n")

    # Step 3: Save to RAG database
    console.print("[bold]Step 3:[/bold] Saving to database...")
    save_markets(markets, niches)
    console.print("Done\n")

    # Step 4: Show best niches from learning loop
    console.print("[bold]Step 4:[/bold] Best niches based on past performance:")
    rankings = get_best_niches()
    if rankings:
        for r in rankings:
            console.print(f"  {r['niche']}: {r['accuracy']:.0f}% accuracy")
    else:
        console.print("  No data yet - start logging outcomes to build history!")

    # Step 5: Chat
    console.print("\n[bold green]Pipeline complete! Starting chat...[/bold green]")
    console.print("[dim]Ask about markets, niches, or trading strategies. Type 'exit' to quit.[/dim]\n")

    while True:
        user_input = console.input("[bold yellow]You: [/bold yellow]")
        if user_input.lower() in ("exit", "quit"):
            break
        if not user_input.strip():
            continue
        console.print("[dim]Thinking...[/dim]")
        response = chat(user_input)
        console.print(f"\n[bold blue]Agent:[/bold blue] {response}\n")

if __name__ == "__main__":
    run_pipeline()