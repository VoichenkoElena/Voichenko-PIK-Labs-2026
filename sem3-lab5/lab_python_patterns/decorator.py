from .figures import Figure

class FigureDecorator(Figure):
    def __init__(self, figure: Figure):
        self._figure = figure

class LoggingDecorator(FigureDecorator):
    def area(self):
        print(f"[LOG] Вычисление площади для {self._figure.__class__.__name__}...")
        return self._figure.area()

    def volume(self):
        return self._figure.volume()