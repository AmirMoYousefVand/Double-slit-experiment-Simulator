# Young Double-Slit Simulator · Release and download guide

[Project README](README.md) · [مستند فارسی](README-fa.md) · [All releases](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases)

## Web edition

[Open the browser edition](https://amirmoyousefvand.github.io/Double-slit-experiment-Simulator/?lang=en) · [فارسی](https://amirmoyousefvand.github.io/Double-slit-experiment-Simulator/?lang=fa)

A bilingual optics lab for investigating two-slit diffraction, phase and coherence in the classroom. A Fraunhofer model predicts the detector intensity. The desktop quantum view samples individual detection events for photons, electrons and C₆₀, and an interactive presentation connects the observations with historical experiments. The Pages edition is a static site, with touch and keyboard support and English/Persian layout. The web update is deployed separately from the Windows package.

Use the [interactive course presentation](https://amirmoyousefvand.github.io/Double-slit-experiment-Simulator/presentation.html?lang=en) for guided lessons, the classroom quiz and teaching visualizations.

- Added a static workbench for optical settings, detector and intensity profiles, and experiment CSV.
- Added animated wavefronts, optional S₀ and a transparent plate, a draggable inspection point and live optical path lengths.
- Added local MathJax rendering in the theory and analysis tabs.
- Exported the existing Flask classroom presentation to a static bilingual page with its original illustrations, visualizations and quiz.

![Browser workbench preview](docs/web-en.png)

## Windows v1.4.0

Download [`Young_Double_Slit_Simulator.exe`](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/download/v1.4.0/Young_Double_Slit_Simulator.exe) under **Assets** on the [v1.4.0 release](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/tag/v1.4.0). Run the downloaded EXE on 64-bit Windows. The portable build includes its runtime.

SHA‑256 · `4bf6a0bc22bc4bb85f66d174cc362041deb32389c55cfb0157a9f11a606e2ed7`

Set a visible source. Compare the central fringe and nearby maxima while varying slit separation. Introduce a slab on Windows or use relative phase on the web to move the pattern. Switch to the sampled detector and accumulate events, then reduce visibility to compare the pattern. Save the parameters and readings when reporting a result.

## Windows release history

| Version | Changes |
| --- | --- |
| [v1.4.0](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/tag/v1.4.0) | Improved 3D rendering, responsive desktop views and direct apparatus control. Reviewed historical illustrations and quantum-eraser explanation. |
| [v1.3.0](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/tag/v1.3.0) | Added source pre-barrier S₀ and the transparent slab with linked propagation, quantum and export views. |
| [v1.2.0](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/tag/v1.2.0) | Added bilingual interactive web presentation, illustration support and teaching activities. |

## License, credits and support

The desktop source rights are reserved by Amir Mohammad Yousefvand. See the [history illustration credits](assets/images/history/CREDITS.md) for license and attribution on each image. Maintainer **Amir Mohammad Yousefvand** · Implementation, documentation and release verification assistance **OpenAI Codex**. [Support and bug reports](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/issues)

## راهنمای انتشار فارسی

<div dir="rtl" lang="fa">

[باز کردن نسخهٔ وب](https://amirmoyousefvand.github.io/Double-slit-experiment-Simulator/?lang=fa) · [انتشارهای ویندوز](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases) · [مستند فارسی](README-fa.md)

آزمایشگاهی دوزبانه برای بررسی پراش دوشکاف، فاز و همدوسی در کلاس. مدل فراونهوفر شدت پرده را پیش‌بینی می‌کند. نمای کوانتومی دسکتاپ رویدادهای آشکارسازی فوتون، الکترون و فولرن C₆₀ را نمونه‌گیری می‌کند و ارائهٔ تعاملی مشاهدات را به آزمایش‌های تاریخی پیوند می‌دهد. نسخهٔ وب ایستا، واکنش‌گرا و دوزبانه است و جدا از فایل اجرایی ویندوز عرضه می‌شود.

برای اسلایدها، آزمون کلاسی و نمودارهای آموزشی از [ارائهٔ تعاملی درس](https://amirmoyousefvand.github.io/Double-slit-experiment-Simulator/presentation.html?lang=fa) استفاده کنید.

- میز کار ایستا برای تنظیمات اپتیکی، پرده و پروفایل شدت و خروجی CSV اضافه شد.
- جبههٔ موج متحرک، تک‌شکاف S₀، تیغهٔ شفاف، نقطهٔ قابل کشیدن روی پرده و خواندهٔ زندهٔ راه اپتیکی اضافه شدند.
- رندر محلی MathJax در تب‌های مبانی و تحلیل اضافه شد.
- ارائهٔ Flask با تصویرها، نمایش‌های آموزشی و آزمون به صفحهٔ ایستای دوزبانه تبدیل شد.

![تصویر کارگاه وب فارسی](docs/web-fa.png)

### دریافت و استفاده

فایل [`Young_Double_Slit_Simulator.exe`](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/download/v1.4.0/Young_Double_Slit_Simulator.exe) از بخش Assets در [انتشار v1.4.0](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/tag/v1.4.0) دریافت می‌شود. فایل EXE را در ویندوز ۶۴ بیتی اجرا کنید. زمان‌اجرای لازم در بستهٔ قابل‌حمل گنجانده شده است.

یک چشمهٔ مرئی انتخاب کنید. با تغییر فاصلهٔ شکاف‌ها نوار مرکزی و بیشینه‌های نزدیک آن را مقایسه کنید. با افزودن تیغه در ویندوز یا تغییر فاز نسبی در وب، الگو را جابه‌جا کنید. رویدادهای آشکارساز را انباشته کنید و سپس با کاهش دیدپذیری دو الگو را مقایسه کنید. برای گزارش، پارامترها و خوانده‌ها را ذخیره کنید.

### تاریخچهٔ ویندوز

| نسخه | تغییرات |
| --- | --- |
| [v1.4.0](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/tag/v1.4.0) | بهبود رندر سه‌بعدی، چیدمان دسکتاپ و کنترل مستقیم دستگاه. بازبینی تصویرهای تاریخی و توضیح پاک‌کن کوانتومی. |
| [v1.3.0](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/tag/v1.3.0) | افزودن تک‌شکاف چشمهٔ S₀ و تیغهٔ شفاف با پیوند به نماهای انتشار، کوانتومی و خروجی. |
| [v1.2.0](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/releases/tag/v1.2.0) | افزودن ارائهٔ تعاملی دوزبانهٔ وب، تصویرها و فعالیت‌های آموزشی. |

حقوق کد دسکتاپ برای امیرمحمد یوسف‌وند محفوظ است. مجوز و اعتبار هر تصویر در [اعتباردهی تصویرهای تاریخی](assets/images/history/CREDITS.md) آمده است. نگهدارنده **امیرمحمد یوسف‌وند**. همکاری در پیاده‌سازی، مستندات و آزمون انتشار **OpenAI Codex**. [گزارش مشکل](https://github.com/AmirMoYousefVand/Double-slit-experiment-Simulator/issues)

</div>
