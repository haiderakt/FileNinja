"""Main CLI application using Typer."""

import typer
from typing import Optional, List
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.prompt import Confirm

from fileninja.scanner import FileScanner
from fileninja.renamer import (
    RenameEngine,
    ReplaceRule,
    PrefixRule,
    SuffixRule,
    RemoveRule,
    CaseRule,
    NumberingRule
)
from fileninja.history import HistoryManager

app = typer.Typer(
    name="fileninja",
    help="🥷 FileNinja - A lightweight CLI tool for bulk file organization and renaming\n\n"
         "QUICK START:\n"
         "  fileninja scan --path <folder>                    # List files\n"
         "  fileninja preview --path <folder> --replace ' ' '_'  # Preview changes\n"
         "  fileninja rename --path <folder> --replace ' ' '_'   # Execute rename\n"
         "  fileninja undo                                    # Undo last operation\n\n"
         "For detailed help on any command: fileninja COMMAND --help",
    add_completion=False,
    rich_markup_mode="rich"
)

console = Console()


def load_preset_rules(preset_name: str):
    """Load rules from a preset and return as command parameters."""
    from fileninja.presets import PresetManager
    
    manager = PresetManager()
    preset = manager.load_preset(preset_name)
    
    if not preset:
        console.print(f"[red]Preset '{preset_name}' not found.[/red]")
        raise typer.Exit(code=1)
    
    # Extract parameters from preset rules
    params = {
        'pattern': preset.pattern,
        'replace': [],
        'prefix': None,
        'suffix': None,
        'remove': None,
        'lowercase': False,
        'uppercase': False,
        'number': False,
        'number_start': 1,
        'number_digits': 3
    }
    
    for rule in preset.rules:
        if rule.type == "replace":
            params['replace'].append(rule.params.get('old', ''))
            params['replace'].append(rule.params.get('new', ''))
        elif rule.type == "prefix":
            params['prefix'] = rule.params.get('text', '')
        elif rule.type == "suffix":
            params['suffix'] = rule.params.get('text', '')
        elif rule.type == "remove":
            params['remove'] = rule.params.get('text', '')
        elif rule.type == "lowercase":
            params['lowercase'] = True
        elif rule.type == "uppercase":
            params['uppercase'] = True
        elif rule.type == "number":
            params['number'] = True
            params['number_start'] = rule.params.get('start', 1)
            params['number_digits'] = rule.params.get('digits', 3)
    
    if not params['replace']:
        params['replace'] = None
    
    return params


def build_rename_engine(
    replace: Optional[List[str]],
    ignore_case: bool,
    prefix: Optional[str],
    suffix: Optional[str],
    remove: Optional[str],
    lowercase: bool,
    uppercase: bool,
    number: bool,
    number_start: int,
    number_digits: int
) -> RenameEngine:
    """Build a rename engine from CLI options."""
    engine = RenameEngine()
    
    # Add rules based on options
    if replace:
        if len(replace) % 2 != 0:
            console.print("[red]Error: --replace requires pairs of values (old new)[/red]")
            raise typer.Exit(code=1)
        
        for i in range(0, len(replace), 2):
            engine.add_rule(ReplaceRule(replace[i], replace[i + 1], case_sensitive=not ignore_case))
    
    if prefix:
        engine.add_rule(PrefixRule(prefix))
    
    if suffix:
        engine.add_rule(SuffixRule(suffix))
    
    if remove:
        engine.add_rule(RemoveRule(remove))
    
    if lowercase:
        engine.add_rule(CaseRule("lower"))
    elif uppercase:
        engine.add_rule(CaseRule("upper"))
    
    if number:
        engine.add_rule(NumberingRule(start=number_start, digits=number_digits))
    
    return engine


@app.command()
def scan(
    path: str = typer.Option(".", "--path", "-p", help="Path to scan"),
    recursive: bool = typer.Option(False, "--recursive", "-r", help="Scan subdirectories"),
    pattern: Optional[str] = typer.Option(None, "--pattern", help="Filter files by pattern (e.g., '*.txt')")
):
    """
    Scan a directory and display all files.
    
    EXAMPLES:
      fileninja scan                                    # Scan current directory
      fileninja scan --path C:\\Users\\Name\\Downloads    # Scan specific folder
      fileninja scan --path ./photos --recursive        # Include subdirectories
      fileninja scan --pattern "*.jpg"                  # Only show .jpg files
    """
    try:
        scanner = FileScanner(path)
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            progress.add_task(description="Scanning files...", total=None)
            files = scanner.scan(recursive=recursive, pattern=pattern)
        
        if not files:
            console.print("[yellow]No files found matching the criteria.[/yellow]")
            return
        
        # Create a table
        table = Table(title=f"Files in {Path(path).resolve()}")
        table.add_column("Index", style="cyan", width=8)
        table.add_column("Filename", style="green")
        table.add_column("Size", justify="right", style="blue")
        table.add_column("Path", style="dim")
        
        for idx, file_info in enumerate(files, 1):
            size_kb = file_info.size / 1024
            if size_kb < 1:
                size_str = f"{file_info.size}B"
            elif size_kb < 1024:
                size_str = f"{size_kb:.1f}KB"
            else:
                size_str = f"{size_kb/1024:.1f}MB"
            
            table.add_row(
                str(idx),
                file_info.name,
                size_str,
                str(file_info.parent)
            )
        
        console.print(table)
        console.print(f"\n[bold]Total files:[/bold] {len(files)}")
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=1)


@app.command()
def preview(
    path: str = typer.Option(".", "--path", "-p", help="Path to scan"),
    recursive: bool = typer.Option(False, "--recursive", "-r", help="Scan subdirectories"),
    pattern: Optional[str] = typer.Option(None, "--pattern", help="Filter files by pattern"),
    preset: Optional[str] = typer.Option(None, "--preset", help="Use a saved preset"),
    replace: Optional[List[str]] = typer.Option(None, "--replace", help="Replace text (use twice: old new)"),
    ignore_case: bool = typer.Option(False, "--ignore-case", "-i", help="Case-insensitive replace"),
    prefix: Optional[str] = typer.Option(None, "--prefix", help="Add prefix to filenames"),
    suffix: Optional[str] = typer.Option(None, "--suffix", help="Add suffix before extension"),
    remove: Optional[str] = typer.Option(None, "--remove", help="Remove text from filenames"),
    lowercase: bool = typer.Option(False, "--lowercase", help="Convert to lowercase"),
    uppercase: bool = typer.Option(False, "--uppercase", help="Convert to uppercase"),
    number: bool = typer.Option(False, "--number", help="Add sequential numbers"),
    number_start: int = typer.Option(1, "--number-start", help="Starting number for numbering"),
    number_digits: int = typer.Option(3, "--number-digits", help="Number of digits for numbering")
):
    """
    Preview how files will be renamed without making changes.
    
    EXAMPLES:
      # Replace spaces with underscores
      fileninja preview --path ./docs --replace " " "_"
      
      # Add prefix to all files
      fileninja preview --path ./photos --prefix "vacation_"
      
      # Convert to lowercase and replace spaces
      fileninja preview --path ./files --lowercase --replace " " "-"
      
      # Add numbers to files
      fileninja preview --path ./scans --number --number-start 1
      
      # Multiple replacements
      fileninja preview --replace "IMG" "photo" --replace " " "_" --lowercase
    """
    try:
        # Load preset if specified
        if preset:
            preset_params = load_preset_rules(preset)
            # Override pattern from preset if not specified in command
            if not pattern and preset_params['pattern']:
                pattern = preset_params['pattern']
            # Use preset rules if no manual rules specified
            if not any([replace, prefix, suffix, remove, lowercase, uppercase, number]):
                replace = preset_params['replace']
                prefix = preset_params['prefix']
                suffix = preset_params['suffix']
                remove = preset_params['remove']
                lowercase = preset_params['lowercase']
                uppercase = preset_params['uppercase']
                number = preset_params['number']
                number_start = preset_params['number_start']
                number_digits = preset_params['number_digits']
        
        # Scan files
        scanner = FileScanner(path)
        files = scanner.scan(recursive=recursive, pattern=pattern)
        
        if not files:
            console.print("[yellow]No files found matching the criteria.[/yellow]")
            return
        
        # Setup rename engine
        engine = build_rename_engine(
            replace, ignore_case, prefix, suffix, remove,
            lowercase, uppercase, number, number_start, number_digits
        )
        
        if not engine.rules:
            console.print("[yellow]No rename rules specified. Use --help to see available options.[/yellow]")
            return
        
        # Preview changes
        operations = engine.preview(files)
        
        # Validate operations
        is_valid, errors = engine.validate_operations(operations)
        if not is_valid:
            console.print("[red]Validation errors:[/red]")
            for error in errors:
                console.print(f"  • {error}")
            raise typer.Exit(code=1)
        
        # Count changes
        changes = [op for op in operations if op.will_change]
        
        if not changes:
            console.print("[yellow]No files will be renamed with these rules.[/yellow]")
            return
        
        # Show statistics panel
        unchanged = len(operations) - len(changes)
        stats_text = f"[bold]Preview Summary:[/bold]\n\n"
        stats_text += f"✓ Files to rename: [green]{len(changes)}[/green]\n"
        stats_text += f"○ Files unchanged: [dim]{unchanged}[/dim]\n"
        stats_text += f"━ Total files: {len(operations)}\n"
        
        if errors:
            stats_text += f"\n⚠ Warnings: {len(errors)}"
        
        console.print(Panel(stats_text, title="Statistics", border_style="cyan"))
        console.print()
        
        # Display preview
        table = Table(title="Rename Preview")
        table.add_column("Original", style="red")
        table.add_column("→", style="dim", width=3, justify="center")
        table.add_column("New Name", style="green")
        table.add_column("Status", style="cyan")
        
        # Show only files that will change by default, or all if requested
        for op in operations:
            if op.will_change:
                table.add_row(
                    op.original_path.name,
                    "→",
                    op.new_name,
                    "✓ Will change"
                )
        
        console.print(table)
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=1)


@app.command()
def rename(
    path: str = typer.Option(".", "--path", "-p", help="Path to scan"),
    recursive: bool = typer.Option(False, "--recursive", "-r", help="Scan subdirectories"),
    pattern: Optional[str] = typer.Option(None, "--pattern", help="Filter files by pattern"),
    preset: Optional[str] = typer.Option(None, "--preset", help="Use a saved preset"),
    replace: Optional[List[str]] = typer.Option(None, "--replace", help="Replace text (use twice: old new)"),
    ignore_case: bool = typer.Option(False, "--ignore-case", "-i", help="Case-insensitive replace"),
    prefix: Optional[str] = typer.Option(None, "--prefix", help="Add prefix to filenames"),
    suffix: Optional[str] = typer.Option(None, "--suffix", help="Add suffix before extension"),
    remove: Optional[str] = typer.Option(None, "--remove", help="Remove text from filenames"),
    lowercase: bool = typer.Option(False, "--lowercase", help="Convert to lowercase"),
    uppercase: bool = typer.Option(False, "--uppercase", help="Convert to uppercase"),
    number: bool = typer.Option(False, "--number", help="Add sequential numbers"),
    number_start: int = typer.Option(1, "--number-start", help="Starting number for numbering"),
    number_digits: int = typer.Option(3, "--number-digits", help="Number of digits for numbering"),
    on_conflict: str = typer.Option("skip", "--on-conflict", help="How to handle conflicts: skip, number, abort"),
    yes: bool = typer.Option(False, "--yes", "-y", help="Skip confirmation prompt")
):
    """
    Execute the rename operation (CAUTION: This modifies files!).
    
    TIP: Always use 'preview' command first to see what will change!
    
    EXAMPLES:
      # Replace spaces with underscores (with confirmation)
      fileninja rename --path ./downloads --replace " " "_"
      
      # Skip confirmation prompt (use carefully!)
      fileninja rename --path ./files --replace " " "_" --yes
      
      # Add date prefix
      fileninja rename --path ./photos --prefix "2025-11-08_"
      
      # Clean up camera files
      fileninja rename --pattern "IMG_*.jpg" --replace "IMG_" "photo_" --number
      
    IMPORTANT: Use 'fileninja undo' if you make a mistake!
    """
    try:
        # Load preset if specified
        if preset:
            preset_params = load_preset_rules(preset)
            # Override pattern from preset if not specified in command
            if not pattern and preset_params['pattern']:
                pattern = preset_params['pattern']
            # Use preset rules if no manual rules specified
            if not any([replace, prefix, suffix, remove, lowercase, uppercase, number]):
                replace = preset_params['replace']
                prefix = preset_params['prefix']
                suffix = preset_params['suffix']
                remove = preset_params['remove']
                lowercase = preset_params['lowercase']
                uppercase = preset_params['uppercase']
                number = preset_params['number']
                number_start = preset_params['number_start']
                number_digits = preset_params['number_digits']
        
        # Scan files
        scanner = FileScanner(path)
        files = scanner.scan(recursive=recursive, pattern=pattern)
        
        if not files:
            console.print("[yellow]No files found matching the criteria.[/yellow]")
            return
        
        # Setup rename engine
        engine = build_rename_engine(
            replace, ignore_case, prefix, suffix, remove,
            lowercase, uppercase, number, number_start, number_digits
        )
        
        if not engine.rules:
            console.print("[yellow]No rename rules specified. Use --help to see available options.[/yellow]")
            return
        
        # Preview changes
        operations = engine.preview(files)
        
        # Validate operations
        is_valid, errors = engine.validate_operations(operations, on_conflict)
        if not is_valid:
            console.print("[red]Validation errors:[/red]")
            for error in errors:
                console.print(f"  • {error}")
            raise typer.Exit(code=1)
        
        # Count changes
        changes = [op for op in operations if op.will_change]
        
        if not changes:
            console.print("[yellow]No files will be renamed with these rules.[/yellow]")
            return
        
        # Show preview
        console.print(f"\n[bold]Preview of changes:[/bold] {len(changes)} files will be renamed\n")
        
        # Show first few examples
        for i, op in enumerate(changes[:5]):
            console.print(f"  [red]{op.original_path.name}[/red] → [green]{op.new_name}[/green]")
        
        if len(changes) > 5:
            console.print(f"  ... and {len(changes) - 5} more files")
        
        # Confirm
        if not yes:
            confirm = Confirm.ask("\n[bold]Proceed with renaming?[/bold]", default=False)
            if not confirm:
                console.print("[yellow]Operation cancelled.[/yellow]")
                return
        
        # Execute rename
        console.print("\n[bold]Renaming files...[/bold]")
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task(description="Renaming...", total=len(changes))
            
            results = engine.execute(operations, on_conflict=on_conflict)
            
            progress.update(task, completed=len(changes))
        
        # Save to history
        if results:
            history = HistoryManager()
            description = f"Renamed {len(results)} files in {Path(path).resolve()}"
            history.add_entry(results, description)
        
        console.print(f"\n[green]✓ Successfully renamed {len(results)} files![/green]")
        console.print("[dim]Use 'fileninja undo' to revert this operation.[/dim]")
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=1)


@app.command()
def undo():
    """
    Undo the last rename operation.
    
    Safely reverts the most recent batch rename. Files will be restored to their
    original names if they haven't been moved or deleted.
    
    EXAMPLE:
      fileninja undo
      
    NOTE: Only the most recent operation can be undone. Always preview changes first!
    """
    try:
        history = HistoryManager()
        last_entry = history.get_last_entry()
        
        if not last_entry:
            console.print("[yellow]No operations to undo.[/yellow]")
            return
        
        # Show what will be undone
        console.print(Panel(
            f"[bold]Operation to undo:[/bold]\n"
            f"Timestamp: {last_entry.timestamp}\n"
            f"Description: {last_entry.description}\n"
            f"Files affected: {len(last_entry.operations)}",
            title="Undo Preview"
        ))
        
        # Confirm
        confirm = Confirm.ask("\n[bold]Proceed with undo?[/bold]", default=False)
        if not confirm:
            console.print("[yellow]Undo cancelled.[/yellow]")
            return
        
        # Perform undo
        console.print("\n[bold]Undoing operation...[/bold]")
        success = history.undo_last()
        
        if success:
            console.print("[green]✓ Successfully undone![/green]")
        else:
            console.print("[red]Could not undo operation. Some files may have been moved or deleted.[/red]")
            
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=1)


@app.command()
def history(
    limit: int = typer.Option(10, "--limit", "-l", help="Number of operations to show")
):
    """
    View the history of rename operations.
    
    Shows a log of recent rename operations with timestamps and file counts.
    
    EXAMPLES:
      fileninja history              # Show last 10 operations
      fileninja history --limit 20   # Show last 20 operations
    """
    try:
        history_mgr = HistoryManager()
        entries = history_mgr.get_entries(limit=limit)
        
        if not entries:
            console.print("[yellow]No history found.[/yellow]")
            return
        
        table = Table(title="Rename History")
        table.add_column("Index", style="cyan", width=8)
        table.add_column("Timestamp", style="blue")
        table.add_column("Files", style="green", justify="right")
        table.add_column("Description", style="white")
        
        for idx, entry in enumerate(entries, 1):
            timestamp = entry.timestamp.split('T')[0] + ' ' + entry.timestamp.split('T')[1][:8]
            table.add_row(
                str(idx),
                timestamp,
                str(len(entry.operations)),
                entry.description or "[dim]No description[/dim]"
            )
        
        console.print(table)
        console.print(f"\n[dim]Showing last {len(entries)} operations[/dim]")
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=1)


@app.command()
def version():
    """
    Show FileNinja version and information.
    
    EXAMPLE:
      fileninja version
    """
    from fileninja import __version__
    console.print(f"[bold]FileNinja[/bold] version {__version__}")
    console.print("🥷 A lightweight CLI tool for bulk file organization and renaming")
    console.print("\n[dim]For help: fileninja --help")
    console.print("For command help: fileninja COMMAND --help[/dim]")


# Create preset subcommand group
preset_app = typer.Typer(help="Manage rename presets")
app.add_typer(preset_app, name="preset")


@preset_app.command("save")
def preset_save(
    name: str = typer.Argument(..., help="Name for the preset"),
    description: str = typer.Option("", "--description", "-d", help="Description of the preset"),
    pattern: Optional[str] = typer.Option(None, "--pattern", help="File pattern to apply"),
    replace: Optional[List[str]] = typer.Option(None, "--replace", help="Replace text (use twice: old new)"),
    prefix: Optional[str] = typer.Option(None, "--prefix", help="Add prefix to filenames"),
    suffix: Optional[str] = typer.Option(None, "--suffix", help="Add suffix before extension"),
    remove: Optional[str] = typer.Option(None, "--remove", help="Remove text from filenames"),
    lowercase: bool = typer.Option(False, "--lowercase", help="Convert to lowercase"),
    uppercase: bool = typer.Option(False, "--uppercase", help="Convert to uppercase"),
    number: bool = typer.Option(False, "--number", help="Add sequential numbers"),
    number_start: int = typer.Option(1, "--number-start", help="Starting number"),
    number_digits: int = typer.Option(3, "--number-digits", help="Number of digits")
):
    """
    Save a preset for reuse.
    
    EXAMPLES:
      # Save a simple preset
      fileninja preset save clean-spaces --replace " " "_" --lowercase
      
      # Save a photo organizing preset
      fileninja preset save photos --pattern "*.jpg" --replace "IMG" "photo" --number
      
      # Save with description
      fileninja preset save docs -d "Organize documents" --prefix "doc_" --lowercase
    """
    try:
        from fileninja.presets import PresetManager, Preset, PresetRule
        
        # Build rules list
        rules = []
        
        if replace and len(replace) >= 2:
            for i in range(0, len(replace), 2):
                if i + 1 < len(replace):
                    rules.append(PresetRule(type="replace", params={"old": replace[i], "new": replace[i+1]}))
        
        if prefix:
            rules.append(PresetRule(type="prefix", params={"text": prefix}))
        
        if suffix:
            rules.append(PresetRule(type="suffix", params={"text": suffix}))
        
        if remove:
            rules.append(PresetRule(type="remove", params={"text": remove}))
        
        if lowercase:
            rules.append(PresetRule(type="lowercase", params={}))
        
        if uppercase:
            rules.append(PresetRule(type="uppercase", params={}))
        
        if number:
            rules.append(PresetRule(type="number", params={"start": number_start, "digits": number_digits}))
        
        if not rules:
            console.print("[yellow]No rules specified. Use --help to see available options.[/yellow]")
            return
        
        # Create preset
        preset = Preset(
            name=name,
            description=description,
            rules=rules,
            pattern=pattern
        )
        
        # Save preset
        manager = PresetManager()
        manager.save_preset(preset)
        
        console.print(f"[green]✓ Preset '{name}' saved successfully![/green]")
        console.print(f"\nUse it with: [cyan]fileninja rename --preset {name}[/cyan]")
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=1)


@preset_app.command("list")
def preset_list():
    """
    List all saved presets.
    
    EXAMPLE:
      fileninja preset list
    """
    try:
        from fileninja.presets import PresetManager
        
        manager = PresetManager()
        presets = manager.list_presets()
        
        if not presets:
            console.print("[yellow]No presets found.[/yellow]")
            console.print("\nCreate one with: [cyan]fileninja preset save NAME [OPTIONS][/cyan]")
            return
        
        table = Table(title="Saved Presets")
        table.add_column("Name", style="cyan", width=20)
        table.add_column("Pattern", style="blue", width=15)
        table.add_column("Rules", style="green", justify="right")
        table.add_column("Description", style="white")
        
        for preset in presets:
            table.add_row(
                preset.name,
                preset.pattern or "[dim]all[/dim]",
                str(len(preset.rules)),
                preset.description or "[dim]No description[/dim]"
            )
        
        console.print(table)
        console.print(f"\n[dim]Use: fileninja preset show NAME for details[/dim]")
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=1)


@preset_app.command("show")
def preset_show(
    name: str = typer.Argument(..., help="Name of the preset to show")
):
    """
    Show details of a preset.
    
    EXAMPLE:
      fileninja preset show clean-spaces
    """
    try:
        from fileninja.presets import PresetManager
        
        manager = PresetManager()
        preset = manager.load_preset(name)
        
        if not preset:
            console.print(f"[red]Preset '{name}' not found.[/red]")
            return
        
        # Display preset details
        info = f"[bold]Preset:[/bold] {preset.name}\n\n"
        
        if preset.description:
            info += f"[bold]Description:[/bold] {preset.description}\n\n"
        
        if preset.pattern:
            info += f"[bold]Pattern:[/bold] {preset.pattern}\n\n"
        
        info += f"[bold]Rules:[/bold]\n"
        for i, rule in enumerate(preset.rules, 1):
            info += f"  {i}. {rule.type}"
            if rule.params:
                params_str = ", ".join(f"{k}={v}" for k, v in rule.params.items())
                info += f" ({params_str})"
            info += "\n"
        
        console.print(Panel(info, title=f"Preset: {name}", border_style="cyan"))
        console.print(f"\n[dim]Use with: fileninja rename --preset {name}[/dim]")
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=1)


@preset_app.command("delete")
def preset_delete(
    name: str = typer.Argument(..., help="Name of the preset to delete")
):
    """
    Delete a preset.
    
    EXAMPLE:
      fileninja preset delete old-preset
    """
    try:
        from fileninja.presets import PresetManager
        
        manager = PresetManager()
        
        # Confirm deletion
        confirm = Confirm.ask(f"[bold]Delete preset '{name}'?[/bold]", default=False)
        if not confirm:
            console.print("[yellow]Deletion cancelled.[/yellow]")
            return
        
        success = manager.delete_preset(name)
        
        if success:
            console.print(f"[green]✓ Preset '{name}' deleted successfully![/green]")
        else:
            console.print(f"[red]Preset '{name}' not found.[/red]")
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
