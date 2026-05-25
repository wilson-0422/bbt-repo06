from dataclasses import dataclass

import cv2

from src.logger import logger
from src.utils.image import ImageUtils

# Try to get monitor info, but provide fallback for headless environments
try:
    from screeninfo import get_monitors
    monitor_window = get_monitors()[0]
    DEFAULT_WIDTH, DEFAULT_HEIGHT = monitor_window.width, monitor_window.height
except Exception:
    # Fallback for headless environments (e.g., Docker containers)
    DEFAULT_WIDTH, DEFAULT_HEIGHT = 1920, 1080


@dataclass
class ImageMetrics:
    # TODO: Move TEXT_SIZE, etc here and find a better class name
    window_width, window_height = DEFAULT_WIDTH, DEFAULT_HEIGHT
    # for positioning image windows
    window_x, window_y = 0, 0
    reset_pos = [0, 0]


class InteractionUtils:
    """Perform primary functions such as displaying images and reading responses"""

    image_metrics = ImageMetrics()

    @staticmethod
    def show(name, origin, pause=1, resize=False, reset_pos=None, config=None):
        image_metrics = InteractionUtils.image_metrics
        if origin is None:
            logger.info(f"'{name}' - NoneType image to show!")
            if pause:
                cv2.destroyAllWindows()
            return
        if resize:
            if not config:
                raise Exception("config not provided for resizing the image to show")
            img = ImageUtils.resize_util(origin, config.dimensions.display_width)
        else:
            img = origin

        # Check if we're in a headless environment (no display)
        try:
            if not is_window_available(name):
                cv2.namedWindow(name)

            cv2.imshow(name, img)

            if reset_pos:
                image_metrics.window_x = reset_pos[0]
                image_metrics.window_y = reset_pos[1]

            cv2.moveWindow(
                name,
                image_metrics.window_x,
                image_metrics.window_y,
            )

            h, w = img.shape[:2]

            # Set next window position
            margin = 25
            w += margin
            h += margin

            w, h = w // 2, h // 2
            if image_metrics.window_x + w > image_metrics.window_width:
                image_metrics.window_x = 0
                if image_metrics.window_y + h > image_metrics.window_height:
                    image_metrics.window_y = 0
                else:
                    image_metrics.window_y += h
            else:
                image_metrics.window_x += w

            if pause:
                logger.info(
                    f"Showing '{name}'\n\t Press Q on image to continue. Press Ctrl + C in terminal to exit"
                )

                wait_q()
                InteractionUtils.image_metrics.window_x = 0
                InteractionUtils.image_metrics.window_y = 0
        except cv2.error as e:
            # In headless environments, GUI operations will fail
            # Just log a message and continue processing
            logger.debug(f"Cannot display image '{name}' in headless environment: {e}")
            if pause:
                logger.info(f"Image '{name}' ready (headless mode - no display)")


@dataclass
class Stats:
    # TODO Fill these for stats
    # Move qbox_vals here?
    # badThresholds = []
    # veryBadPoints = []
    files_moved = 0
    files_not_moved = 0


def wait_q():
    esc_key = 27
    while cv2.waitKey(1) & 0xFF not in [ord("q"), esc_key]:
        pass
    cv2.destroyAllWindows()


def is_window_available(name: str) -> bool:
    """Checks if a window is available"""
    try:
        cv2.getWindowProperty(name, cv2.WND_PROP_VISIBLE)
        return True
    except Exception as e:
        print(e)
        return False
