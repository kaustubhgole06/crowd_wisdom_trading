from agents.chat_agent import chat
from rich.console import Console

console = Console()

console.print("\n[bold green]Crowd Wisdom Trading - Chat Interface[/bold green]")
console.print("[dim]Ask me about prediction markets, niches, or trading strategies.[/dim]")
console.print("[dim]Type 'exit' to quit.[/dim]\n")

while True:
    user_input = console.input("[bold yellow]You: [/bold yellow]")
    
    if user_input.lower() in ("exit", "quit"):
        console.print("[dim]Goodbye![/dim]")
        break
    
    if not user_input.strip():
        continue
    
    console.print("[dim]Thinking...[/dim]")
    response = chat(user_input)
    console.print(f"\n[bold blue]Agent:[/bold blue] {response}\n")