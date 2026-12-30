import pytest
from npe2 import PluginManager


def test_theme_is_available_in_napari():
    from napari.utils.theme import available_themes, get_theme

    pm = PluginManager.instance()
    pm.discover()
    contributed = {
        theme.id: theme
        for theme in pm.get_manifest('ndev-themes').contributions.themes
    }
    assert set(contributed) == {'ndev-cozy'}

    from napari.plugins import _initialize_plugins

    _initialize_plugins()
    assert 'ndev-cozy' in available_themes()

    canvas = contributed['ndev-cozy'].colors.canvas
    assert get_theme('ndev-cozy').canvas.as_rgb_tuple() == (
        canvas.as_rgb_tuple()
    )


def _luminance(color):
    channels = [value / 255 for value in color.as_rgb_tuple()[:3]]
    red, green, blue = (
        c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
        for c in channels
    )
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


# The pairs and WCAG 2.1 AA limits of napari's theme_sample.py example
@pytest.mark.parametrize(
    ('background', 'foreground', 'minimum'),
    [
        ('background', 'text', 4.5),
        ('primary', 'text', 4.5),
        ('foreground', 'text', 4.5),
        ('current', 'text', 4.5),
        ('highlight', 'text', 4.5),
        ('console', 'text', 4.5),
        ('background', 'icon', 3),
        ('primary', 'icon', 3),
        ('current', 'icon', 3),
    ],
)
def test_contrast_meets_wcag_aa(background, foreground, minimum):
    pm = PluginManager.instance()
    pm.discover()
    for theme in pm.get_manifest('ndev-themes').contributions.themes:
        dark, light = sorted(
            _luminance(getattr(theme.colors, role))
            for role in (background, foreground)
        )
        assert (light + 0.05) / (dark + 0.05) >= minimum, theme.id
