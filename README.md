# Young Double-Slit Simulator

Explore optical interference and diffraction, then build the same pattern one simulated particle at a time.

[Windows download](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/latest) · [Release notes](RELEASE_NOTES.md) · [فارسی](#راهنمای-فارسی) · [Issues](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/issues)

![Young Double-Slit Simulator desktop interface](docs/preview.png)

## Download and run

1. Get [`Young_Double_Slit_Simulator.exe`](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/download/v1.4.0/Young_Double_Slit_Simulator.exe) from [Releases](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/latest).
2. Run it on Windows x64. The standalone build includes its Python runtime.
3. Switch languages from the window header, or open it from the [CFU laboratory](https://github.com/AmirMoYousefVand/Virtual-Physics-Laboratory).

## Features

- **Classical Fraunhofer optics** · Adjust wavelength, slit separation and width, detector distance, and a transparent plate.
- **Quantum experiments** · Accumulate photon, electron, or C₆₀ detections and compare the pattern with which-way detection enabled.
- **Interactive bench** · Move optical controls directly on the schematic and inspect the apparatus in its responsive 3D view.
- **Teaching and export** · Use the analysis tabs, history and quiz. Export plots, CSV, Word reports, OBJ, and a lab archive.

English and Persian are available in the app, with a mirrored layout for Persian.

## Run from source

Use Python 3.11 or later on Windows.

```powershell
python -m pip install -r requirements.txt
python main.py
python test_simulator.py
```

To generate the standalone executable, install PyInstaller and run `python -m PyInstaller --noconfirm Young_Double_Slit_Simulator.spec`. The build output is in `dist/`.

## راهنمای فارسی

<div dir="rtl" lang="fa">

**شبیه‌ساز آزمایش دوشکاف یانگ**

تداخل و پراش نور را بررسی کنید و سپس الگو را با ثبت تک‌ذره‌ها بسازید.

مدل کلاسیکی و کوانتومی، میز اپتیک قابل تنظیم، نمای سه‌بعدی، نمودار و محاسبات، تاریخچه و آزمون آموزشی، خروجی‌های CSV، Word و OBJ.

فایل [`Young_Double_Slit_Simulator.exe`](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/download/v1.4.0/Young_Double_Slit_Simulator.exe) را از Releases دریافت کنید و در ویندوز ۶۴ بیتی اجرا کنید. زبان از سربرگ برنامه تغییر می‌کند.

[راهنمای فارسی](Readme_Fa.md)

حقوق کد شبیه‌ساز برای امیرمحمد یوسف‌وند محفوظ است. شرایط استفاده از تصویرها در اعتباردهی هر تصویر ثبت شده است.

</div>

## License and credits

The simulator is © 2026 Amir Mohammad Yousefvand, all rights reserved. Historical illustrations retain their [individual terms and credits](assets/images/history/CREDITS.md). The bundled fonts use the SIL Open Font License 1.1. See [Vazirmatn](assets/fonts/Vazirmatn-OFL.txt) and [Space Grotesk](assets/fonts/SpaceGrotesk-OFL.txt).


## Contributors and contact

Maintainer · **Amir Mohammad Yousefvand**, Farhangian University, Shahid Bahonar Campus, Arak.
Release engineering, interface refinements, verification and documentation assistance · **OpenAI Codex**.

Use [GitHub Issues](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/issues) for bugs, questions, and feedback.
