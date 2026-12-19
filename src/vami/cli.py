import typer
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

app = typer.Typer(
    name="vami",
    help="Vami - Personal AI Voice assistant",
    no_args_is_help=True
)

console=Console()
@app.command()
def start():
    """Start the Vami AI Assistant"""
    console.print(
        Panel(
            "[bold cyan] Welcome to Vami AI [/bold cyan]\n"  
            "Your Personal AI Assistant",
            title="VAMI",
            border_style="cyan"
        )
    )
    while True:
        try:
            message = console.input("[bold green] You > [/bold green]").strip()
            if message.lower() in {"exit","quit"}:
                console.print("[yellow]Goodbye![/yellow]")
                break
            if not message:
                continue
            response = Text()
            response.append('Vami >',style="bold cyan")
            response.append(f"You said: {message}")
            console.print(response)
        except(KeyboardInterrupt,EOFError):
            console.print("\n[yellow]Vami stopped.[/yellow]")
            break
    
@app.command()
def status():
    """Display Vami application status"""
    console.print("[bold green]Vami CLI is ready.[/bold green]")

def main():
    app()
    
if __name__=="__main__":
    main()