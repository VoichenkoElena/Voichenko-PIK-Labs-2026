from .figures import Cube, Cone, Figure

class FigureFactory:
    @staticmethod
    def create_figure(figure_type: str, *args) -> Figure:
        fig_type = figure_type.lower()
        if fig_type == "куб":
            return Cube(*args)
        elif fig_type == "конус":
            return Cone(*args)
        else:
            raise ValueError(f"Неизвестная фигура: {figure_type}")