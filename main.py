import requests
import sys
from rich.console import Console
from rich.table import Table

def fetch_data():
    console = Console()
    console.print(f"[bold yellow]Running on Python: {sys.version.split()[0]}[/bold yellow]")
    console.print("[bold green]Starting Data Fetch...[/bold green]")
    
    try:
        # 簡單的 API 請求
        response = requests.get("https://httpbin.org/json", timeout=5)
        data = response.json()
        
        table = Table(title="Demo Data from HttpBin")
        table.add_column("Key", style="cyan", no_wrap=True)
        table.add_column("Value", style="magenta")

        # 顯示前幾筆資料
        if 'slideshow' in data:
            for key, value in list(data['slideshow'].items())[:3]:
                table.add_row(key, str(value))
        
        console.print(table)
        console.print("[bold blue]Success! uv is working perfectly.[/bold blue]")
        
    except Exception as e:
        console.print(f"[bold red]Error: {e}[/bold red]")

if __name__ == "__main__":
    fetch_data()