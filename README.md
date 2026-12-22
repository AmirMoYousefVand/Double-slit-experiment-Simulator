# Young Double-Slit Simulator

[Open in browser](https://amirmoyousefvand.github.io/Double-slit-experiment-Simulator/?lang=en) · [Windows releases](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases) · [فارسی](README-fa.md) · [Release guide](RELEASE_NOTES.md)

A bilingual optics lab for investigating two-slit diffraction, phase and coherence in the classroom. A Fraunhofer model predicts the detector intensity. The desktop quantum view samples individual detection events for photons, electrons and C₆₀, and an interactive presentation connects the observations with historical experiments.

![Browser workbench screenshot](docs/web-en.png)

Desktop preview · [PNG](docs/preview.png)

- [Start using the laboratory](#start-using-the-laboratory)
- [Capabilities](#capabilities)
- [How the model works](#how-the-model-works)
- [Suggested lab procedure](#suggested-lab-procedure)
- [Source and build](#source-and-build)
- [License and assets](#license-and-assets)
- [Contributors](#contributors)
- [Support and repository](#support-and-repository)

## Start using the laboratory

### Browser

The static site runs directly in a current browser with no installation. It adapts to phones, tablets and desktops in portrait and landscape. Use the language control for Persian RTL or English LTR. Drag the marked schematic controls by touch or mouse, or use the corresponding keyboard and numeric inputs.

Use the [interactive course presentation](https://amirmoyousefvand.github.io/Double-slit-experiment-Simulator/presentation.html?lang=en) for guided lessons, the classroom quiz and teaching visualizations.

For development or offline review, run `python -m http.server 8000 --directory docs` · [localhost:8000](http://localhost:8000/)


### Windows

Download [`Young_Double_Slit_Simulator.exe`](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/download/v1.4.0/Young_Double_Slit_Simulator.exe) · [v1.4.0](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/tag/v1.4.0)

Run the downloaded EXE on 64-bit Windows. The portable build includes its runtime.

## Capabilities
| Area | Windows application |
| --- | --- |
| Sources and media | Six presets, editable wavelength and fringe spacing, medium refractive index, optional pre-barrier slit S₀ and a transparent slab in one arm with editable thickness and refractive index |
| Optical geometry | Slit width and separation, screen distance, source alignment and live fringe shift, angular separation, maxima, minima and missing-order values |
| Quantum mode | Photon, electron and C₆₀ source modes, kinetic energy and speed controls, de Broglie wavelength, adjustable which-path distinguishability and Monte Carlo accumulation |
| Views | 2D detector, 1D intensity profile, draggable 2D bench, rotatable and zoomable 3D apparatus, calculation cards, illustrated history, and contextual guide |
| Exports | CSV measurements, editable Word equations in DOCX, OBJ/MTL with the detector texture, high-resolution PNG, applicable SVG images, and combined ZIP export |
| Classroom | Bilingual historical slides, conceptual explanations and quizzes, a local Flask presentation and its static Pages counterpart |

**Browser workbench.** Change wavelength, index, slit spacing and width, screen distance, angle of the incident beam, relative phase and visibility. Insert the S₀ aperture or place a glass plate in either path. Drag the detector inspection point to read both path lengths, their difference and the normalized intensity. See wavefronts and fringes on the bench, sample individual events, and export readings to CSV. MathJax renders the equations locally. The separate course presentation retains the original slides and quiz. The 3D view and detailed particle-energy controls live in the Windows edition.

![Interactive apparatus](docs/web-apparatus-en.png)




## How the model works

At normal incidence, with slit width $a$, center separation $d$, vacuum wavelength $\lambda_0$, and refractive index $n$, the wavelength in the medium is $\lambda=\lambda_0/n$. For equal, coherent illumination the detector intensity is proportional to

$$I(	heta) = I_0\,\operatorname{sinc}^2\!\left(rac{\pi a\sin	heta}{\lambda}ight)
\cos^2\!\left(rac{\pi d\sin	heta}{\lambda}+rac{\phi}{2}ight).$$

A plate of thickness $t$ and index $n_s$ changes one arm’s optical path by $(n_s-n)t$. A single-slit minimum cancels an interference maximum when their angles coincide. Near the axis the fringe spacing is approximately $\lambda L/d$. For massive particles in the desktop model the de Broglie wavelength is $h/p$; the modeled intensity sets the probability density used for the sampled screen coordinates.

The browser uses an ideal far-field pattern and an adjustable visibility factor. A common detector histogram does not show interference when which-path alternatives are fully distinguishable. In a quantum-eraser experiment, complementary patterns can appear in sorted joint results while the combined detection pattern stays unchanged.

[Interference in Young’s double-slit experiment](https://openstax.org/books/university-physics-volume-3/pages/3-2-mathematics-of-interference)


## Suggested lab procedure

Set a visible source. Compare the central fringe and nearby maxima while varying slit separation. Introduce a slab on Windows or use relative phase on the web to move the pattern. Switch to the sampled detector and accumulate events, then reduce visibility to compare the pattern. Save the parameters and readings when reporting a result.

## Source and build

The desktop code lives in `physics/`, `ui/` and `utils/`. `web/app.py` implements the optional original Flask lesson server. `docs/presentation.html` is its static export. `docs/web-assets/optics.js` implements the standalone far-field browser model.

Use Python 3.11 with Tk available. These commands install the listed dependencies in a local virtual environment:

```powershell
git clone https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator.git
cd Double-slit-experiment-Simulator
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python main.py
.venv\Scripts\python test_simulator.py
```

To rebuild the Windows executable:

```powershell
.venv\Scripts\python -m pip install pyinstaller
.venv\Scripts\python -m PyInstaller --noconfirm Young_Double_Slit_Simulator.spec
```

Output files are placed under `dist/`.
Run `python -m web.app` for the original local Flask presentation on `http://127.0.0.1:5055/`.


## License and assets

The desktop source rights are reserved by Amir Mohammad Yousefvand. See the [history illustration credits](assets/images/history/CREDITS.md) for license and attribution on each image. Vazirmatn and Space Grotesk are distributed under the SIL Open Font License 1.1. Browser dependencies retain their notices under `docs/web-assets/`.

## Contributors

- **Amir Mohammad Yousefvand** — project author and maintainer.
- **OpenAI Codex** — web implementation, documentation and verification assistance.

## Support and repository

Use [GitHub Issues](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/issues) to provide reproduction steps, locale, OS/browser version, viewport size and expected behavior. [Project repository](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator)
