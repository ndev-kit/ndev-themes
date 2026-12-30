# ndev-themes

[![License BSD-3](https://img.shields.io/pypi/l/ndev-themes.svg?color=green)](https://github.com/ndev-kit/ndev-themes/raw/main/LICENSE)
[![PyPI](https://img.shields.io/pypi/v/ndev-themes.svg?color=green)](https://pypi.org/project/ndev-themes)
[![Python Version](https://img.shields.io/pypi/pyversions/ndev-themes.svg?color=green)](https://python.org)
[![ci](https://github.com/ndev-kit/ndev-themes/actions/workflows/ci.yml/badge.svg)](https://github.com/ndev-kit/ndev-themes/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/ndev-kit/ndev-themes/branch/main/graph/badge.svg)](https://codecov.io/gh/ndev-kit/ndev-themes)
[![napari hub](https://img.shields.io/endpoint?url=https://api.napari-hub.org/shields/ndev-themes)](https://napari-hub.org/plugins/ndev-themes)
[![npe2](https://img.shields.io/badge/plugin-npe2-blue?link=https://napari.org/stable/plugins/index.html)](https://napari.org/stable/plugins/index.html)
[![Copier](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-purple.json)](https://github.com/copier-org/copier)

napari themes for the ndev-kit, for fun

----------------------------------

This [napari] plugin was generated with [copier] using the [napari-plugin-template].

This plugin provides themes for napari, which can be selected in the napari settings (Preferences > Appearance). This is intended to be a fun way to test that napari plugin themes are working as expected and for learning to share this information and support users. You still may find these useful!

### Cozy Theme

A warm and cozy theme with brownish colors, intended to introduce a gray canvas for different visualizations.

![napari's theme sample in ndev-cozy, with an image, labels and points in 3D](https://raw.githubusercontent.com/ndev-kit/ndev-themes/main/resources/ndev-cozy.png)

Text and icons meet the WCAG 2.1 AA contrast limits for the color pairs in napari's [theme sample], shown here on the right. To open the same view with [uv]:

```bash
uv run https://raw.githubusercontent.com/ndev-kit/ndev-themes/main/resources/theme_sample.py
```

## Installation

You can install `ndev-themes` via [pip]:

```bash
pip install ndev-themes
```

If napari is not already installed, you can install `ndev-themes` with napari and Qt via:

```bash
pip install "ndev-themes[all]"
```

The themes need napari 0.7 or newer. On older versions napari still works, but the themes may not show up.


To install latest development version :

```bash
pip install git+https://github.com/ndev-kit/ndev-themes.git
```

## Contributing
Contributions are welcome! See the [ndev-kit contributing guide](https://github.com/ndev-kit/.github/blob/main/CONTRIBUTING.md) for setup and tests.

## License

Distributed under the terms of the [BSD-3] license,
"ndev-themes" is free and open source software

## Issues

If you encounter any problems, please [file an issue] along with a detailed description.

[napari]: https://github.com/napari/napari
[copier]: https://copier.readthedocs.io/en/stable/
[@napari]: https://github.com/napari
[MIT]: http://opensource.org/licenses/MIT
[BSD-3]: http://opensource.org/licenses/BSD-3-Clause
[GNU GPL v3.0]: http://www.gnu.org/licenses/gpl-3.0.txt
[GNU LGPL v3.0]: http://www.gnu.org/licenses/lgpl-3.0.txt
[Apache Software License 2.0]: http://www.apache.org/licenses/LICENSE-2.0
[Mozilla Public License 2.0]: https://www.mozilla.org/media/MPL/2.0/index.txt
[napari-plugin-template]: https://github.com/napari/napari-plugin-template

[file an issue]: https://github.com/ndev-kit/ndev-themes/issues

[napari]: https://github.com/napari/napari
[pip]: https://pypi.org/project/pip/
[PyPI]: https://pypi.org/
[theme sample]: https://napari.org/stable/gallery/theme_sample.html
[uv]: https://docs.astral.sh/uv/
