import typer

from rich.console import Console
from rich.panel import Panel
from rich.live import Live
from rich.markdown import Markdown

from prompt_toolkit import PromptSession
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.history import InMemoryHistory
from prompt_toolkit.formatted_text import HTML

from vami.core.assistant import VamiAssistant


app = typer.Typer(
    name="vami",
    help="Vami - Personal AI Voice Assistant",
    no_args_is_help=True
)

console = Console()
bindings = KeyBindings()


@bindings.add("enter")
def submit_message(event):
    event.current_buffer.validate_and_handle()


@bindings.add("escape", "enter")
def insert_newline(event):
    event.current_buffer.insert_text("\n")


@app.command()
def start():
    """Start Vami Assistant."""

    assistant = VamiAssistant()

    session = PromptSession(
        multiline=True,
        key_bindings=bindings,
        history=InMemoryHistory()
    )

    console.print(
        Panel(
            "[bold cyan]Welcome to Vami AI[/bold cyan]\n"
            "Your Personal AI Assistant\n\n"
            "[dim]Enter: Send message\n"
            "Alt + Enter: New line\n"
            "Ctrl + C: Interrupt\n"
            "Ctrl + D: Exit[/dim]",
            title="VAMI",
            border_style="cyan"
        )
    )

    while True:

        try:

            message = session.prompt(
                HTML("<ansigreen><b>You > </b></ansigreen>")
            ).strip()

            if message.lower() in {"exit", "quit"}:
                console.print("[yellow]Goodbye![/yellow]")
                break

            if not message:
                continue

            response = iter(assistant.process(message))

            with console.status(
                "[cyan]Vami is thinking...[/cyan]"
            ):
                first_chunk = next(response, "")

            console.print("[bold cyan]Vami >[/bold cyan]")

            full_response = first_chunk

            with Live(
                Markdown(full_response),
                console=console,
                refresh_per_second=10,
                vertical_overflow="visible"
            ) as live:

                for chunk in response:

                    full_response += chunk

                    live.update(
                        Markdown(full_response)
                    )

            console.print()

        except KeyboardInterrupt:

            console.print(
                "\n[yellow]Interrupted.[/yellow]"
            )

        except EOFError:

            console.print(
                "\n[yellow]Vami stopped.[/yellow]"
            )
            break

        except Exception as error:

            console.print(
                f"\nError: {error}",
                markup=False
            )


@app.command()
def status():
    """Display Vami application status."""

    console.print(
        "[bold green]Vami CLI is ready.[/bold green]"
    )