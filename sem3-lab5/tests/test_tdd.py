import pytest
from lab_python_patterns.factory import FigureFactory
from lab_python_patterns.decorator import LoggingDecorator
from lab_python_patterns.strategy import VolumeCalculator, DoubleStrategy
from lab_python_patterns.figures import Cube

def test_factory_creates_cube():
    cube = FigureFactory.create_figure("куб", 2)
    assert cube.volume() == 8
    assert cube.area() == 24

def test_factory_raises_error():
    with pytest.raises(ValueError):
        FigureFactory.create_figure("шар", 5)

def test_decorator_logs(capsys):
    cube = Cube(3)
    log_cube = LoggingDecorator(cube)
    area = log_cube.area()
    captured = capsys.readouterr()
    assert "[LOG]" in captured.out
    assert area == 54

def test_strategy_double():
    cube = Cube(2)
    calc = VolumeCalculator(DoubleStrategy())
    assert calc.get_volume(cube) == 16