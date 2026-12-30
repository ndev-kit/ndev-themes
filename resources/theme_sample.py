"""Open napari's theme sample with a theme from ndev-themes.

Look around in it:

    uv run https://raw.githubusercontent.com/ndev-kit/ndev-themes/main/resources/theme_sample.py

Remake the README image from a checkout:

    uv run --with . resources/theme_sample.py resources/ndev-cozy.png
"""

# /// script
# requires-python = ">=3.11"
# dependencies = ["ndev-themes", "napari[pyqt6]>=0.10.1"]
# ///

import argparse
from urllib.request import urlopen

import napari
from qtpy.QtTest import QTest
from qtpy.QtWidgets import QApplication

parser = argparse.ArgumentParser()
parser.add_argument('output', nargs='?', help='save a screenshot and close')
parser.add_argument('--theme', default='ndev-cozy')
args = parser.parse_args()

# The sample is a gallery example, so it isn't installed with napari.
url = (
    'https://raw.githubusercontent.com/napari/napari/'
    f'v{napari.__version__}/examples/theme_sample.py'
)
with urlopen(url) as response:
    source = response.read().decode()

# Balls (3D) has an image, labels and points, and needs no download.
sample = {'__name__': 'theme_sample'}
exec(source.replace("'cells3d'", "'balls_3d'"), sample)

viewer = sample['viewer']
viewer.theme = args.theme
# Use the sharpest screen, so the image doesn't depend on where it opened.
screen = max(QApplication.screens(), key=lambda s: s.devicePixelRatio())
corner = screen.availableGeometry()
viewer.window.set_geometry(corner.x() + 40, corner.y() + 40, 1500, 1060)
viewer.dims.ndisplay = 3
viewer.grid.shape = (3, 1)
viewer.grid.enabled = True
QTest.qWait(1000)  # let the window settle before fitting the view
viewer.reset_view()
viewer.scene.camera.angles = (0, -30, 50)

if args.output:
    QTest.qWait(1500)
    viewer.window.screenshot(args.output, canvas_only=False, flash=False)
    viewer.close()
else:
    napari.run()
