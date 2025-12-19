from rich.live import Live
from rich.layout import Layout
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from rich.align import Align

def render_dial(position):
    """
    Renders a stylized dial centered on the current position.
    """
    window_size = 2
    dial_text = Text()
    
    for i in range(position - window_size, position + window_size + 1):
        val = i % 100
        if i == position:
            dial_text.append(f" [{val:02}] ", style="bold green reverse")
        else:
            dial_text.append(f"  {val:02}  ", style="dim")
            
    return Panel(Align.center(dial_text), title="Dial Position", border_style="blue")

def render_stats(total_crossings, landing_on_zero, cross_and_land_at_zero, current_instruction):
    """
    Renders a table of statistics.
    """
    table = Table(show_header=False, box=None)
    table.add_row("Instruction:", f"[yellow]{current_instruction}[/yellow]")
    table.add_row("Total Crossings:", f"[cyan]{total_crossings}[/cyan]")
    table.add_row("Landings on Zero:", f"[magenta]{landing_on_zero}[/magenta]")
    table.add_row("Cross & Land @ 0:", f"[red]{cross_and_land_at_zero}[/red]")
    
    return Panel(table, title="Statistics", border_style="green")

class DialVisualizer:
    def __init__(self):
        self.layout = Layout()
        self.layout.split_column(
            Layout(name="dial", size=3),
            Layout(name="stats", size=6)
        )
        self.live = Live(self.layout, refresh_per_second=10)

    def start(self):
        self.live.start()

    def stop(self):
        self.live.stop()

    def update(self, position, total_crossings, landing_on_zero, cross_and_land_at_zero, current_instruction):
        self.layout["dial"].update(render_dial(position))
        self.layout["stats"].update(render_stats(total_crossings, landing_on_zero, cross_and_land_at_zero, current_instruction))
