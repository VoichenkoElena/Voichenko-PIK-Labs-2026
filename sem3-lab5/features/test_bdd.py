import pytest
from pytest_bdd import scenarios, given, when, then
from lab_python_patterns.factory import FigureFactory
from lab_python_patterns.strategy import VolumeCalculator, DoubleStrategy

scenarios('figures.feature')

@pytest.fixture
def context():
    return {}

@given("существует фабрика фигур")
def factory_exists(context):
    context['factory'] = FigureFactory

@when('я создаю "куб" со стороной 3')
def create_cube(context):
    context['figure'] = context['factory'].create_figure("куб", 3)

@then("объем фигуры должен быть 27")
def check_volume(context):
    assert context['figure'].volume() == 27

@given("есть куб со стороной 2")
def create_cube_2(context):
    context['figure'] = FigureFactory.create_figure("куб", 2)

@when('я использую стратегию "удвоение"')
def use_double_strategy(context):
    calc = VolumeCalculator(DoubleStrategy())
    context['calculated_volume'] = calc.get_volume(context['figure'])

@then("объем должен быть 16")
def check_double_volume(context):
    assert context['calculated_volume'] == 16