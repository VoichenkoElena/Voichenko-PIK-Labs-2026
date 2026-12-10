from .figures import Figure

class VolumeStrategy:
    def calculate(self, figure: Figure):
        pass

class StandardStrategy(VolumeStrategy):
    def calculate(self, figure: Figure):
        return figure.volume()

class DoubleStrategy(VolumeStrategy):
    def calculate(self, figure: Figure):
        return figure.volume() * 2

class VolumeCalculator:
    def __init__(self, strategy: VolumeStrategy):
        self._strategy = strategy

    def get_volume(self, figure: Figure):
        return self._strategy.calculate(figure)