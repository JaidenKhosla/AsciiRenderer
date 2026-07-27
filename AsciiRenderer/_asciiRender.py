import cv2
from cv2.typing import MatLike
import numpy as np


class AsciiRenderer:

    SHADE_MAP: str = "0896547321"[::-1]
    CELL_WIDTH: int = 10
    CELL_HEIGHT: int = 10
    FONT: int = cv2.FONT_HERSHEY_SIMPLEX

    NORMAL = 255/len(SHADE_MAP)
    def __init__(self, SHADE_MAP: str = None, CELL_WIDTH: int = None, CELL_HEIGHT:int = None, FONT: int = None):
        """
        Creates an ASCII Renderer Object

        Args:
            SHADE_MAP (str): The shade map of the ascii renderer. Goes from darkest to lightest. Default is "1237456980".
            CELL_WIDTH (int): How wide you want an individual cell to take up. Default is 10px.
            CELL_HEIGHT (int): How tall you want an individual cell to take up. Default is 10px
            FONT (int): Enum Code for an OpenCV Font. Please use the following:
                cv2.FONT_HERSHEY_SIMPLEX,
                cv2.FONT_HERSHEY_PLAIN,
                cv2.FONT_HERSHEY_DUPLEX,
                cv2.FONT_HERSHEY_COMPLEX,
                cv2.FONT_HERSHEY_TRIPLEX,
                cv2.FONT_HERSHEY_COMPLEX_SMALL,
                cv2.FONT_HERSHEY_SCRIPT_SIMPLEX,
                cv2.FONT_HERSHEY_SCRIPT_COMPLEX
        """
        self.SHADE_MAP = SHADE_MAP or self.SHADE_MAP
        self.CELL_WIDTH = CELL_WIDTH or self.CELL_WIDTH
        self.CELL_HEIGHT = CELL_HEIGHT or self.CELL_HEIGHT
        self.FONT = FONT or self.FONT

    def render(self, img: MatLike) -> MatLike:
        """
        Converts the image into an ASCII render.
        """

        shrunk_dimensions = (img.shape[0]//self.CELL_HEIGHT, img.shape[1]//self.CELL_WIDTH)

        shrunk_image = cv2.resize(img, (shrunk_dimensions[1], shrunk_dimensions[0]), interpolation=cv2.INTER_AREA)
        grayscale_image = cv2.cvtColor(shrunk_image, cv2.COLOR_BGR2GRAY)

        canvas = np.zeros((shrunk_dimensions[0]*self.CELL_HEIGHT, shrunk_dimensions[1]*self.CELL_WIDTH, 3), np.uint8)

        for i in range(shrunk_dimensions[0]):
            for j in range(shrunk_dimensions[1]):

                color = shrunk_image[i, j]

                B = int(color[0])
                G = int(color[1])
                R = int(color[2])


                intensity = grayscale_image[i, j]

                shade_map_idx = int(intensity//self.NORMAL) % len(self.SHADE_MAP)
                character = self.SHADE_MAP[shade_map_idx]

                canvas = cv2.putText(canvas, character, (j * self.CELL_HEIGHT, i * self.CELL_WIDTH,), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (B, G, R), cv2.LINE_AA)

        return canvas
