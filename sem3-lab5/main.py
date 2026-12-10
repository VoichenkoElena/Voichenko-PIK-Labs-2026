from lab_python_patterns.factory import FigureFactory
from lab_python_patterns.decorator import LoggingDecorator
from lab_python_patterns.strategy import VolumeCalculator, DoubleStrategy
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
import pytest
import sys

console = Console()

if __name__ == "__main__":
    console.print(Panel.fit("[bold green]Демонстрация паттернов проектирования[/bold green]"))

    console.print("\n[bold cyan]1. Порождающий паттерн: Фабричный метод[/bold cyan]")
    cube = FigureFactory.create_figure("куб", 4)
    cone = FigureFactory.create_figure("конус", 3, 5)
    
    table = Table(title="Созданные фигуры")
    table.add_column("Фигура", style="magenta")
    table.add_column("Площадь", justify="right")
    table.add_column("Объем", justify="right")
    table.add_row("Куб", f"{cube.area():.2f}", f"{cube.volume():.2f}")
    table.add_row("Конус", f"{cone.area():.2f}", f"{cone.volume():.2f}")
    console.print(table)

    console.print("\n[bold cyan]2. Структурный паттерн: Декоратор[/bold cyan]")
    log_cube = LoggingDecorator(cube)
    console.print("Вызываем расчет площади с логированием:")
    log_cube.area()

    console.print("\n[bold cyan]3. Поведенческий паттерн: Стратегия[/bold cyan]")
    calc = VolumeCalculator(DoubleStrategy())
    console.print(f"Обычный объем куба (сторона 4): [bold yellow]{cube.volume()}[/bold yellow]")
    console.print(f"Удвоенный объем (через стратегию): [bold yellow]{calc.get_volume(cube)}[/bold yellow]")
    
    console.print("\n[bold green]Демонстрация завершена успешно![/bold green]")

    console.print(Panel.fit("[bold blue]Запуск модульных тестов (TDD и BDD)[/bold blue]"))
    
    exit_code_tdd = pytest.main(["-v", "tests/test_tdd.py"])
    exit_code_bdd = pytest.main(["-v", "features/test_bdd.py"])
    
    if exit_code_tdd == 0 and exit_code_bdd == 0:
        console.print("[bold green]Все тесты прошли успешно (PASSED)[/bold green]")
    else:
        console.print("[bold red]Некоторые тесты упали (FAILED)[/bold red]")