import logging
from rich.logging import RichHandler
from rich.console import Console
from rich.theme import Theme

# Custom theme for medical domain
custom_theme = Theme({
    "info": "cyan",
    "warning": "yellow",
    "error": "bold red",
    "critical": "bold white on red",
    "medical": "green",
    "policy": "blue"
})

console = Console(theme=custom_theme)

def setup_logger(name="MedicalAuthAgent"):
    logging.basicConfig(
        level="INFO",
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(console=console, rich_tracebacks=True, show_path=False)]
    )
    return logging.getLogger(name)

logger = setup_logger()
