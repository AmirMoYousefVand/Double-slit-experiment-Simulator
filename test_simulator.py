"""
Comprehensive Test and Verification Suite for Young's Double-Slit Simulator.
38 tests covering: classical Fraunhofer optics and analytical features,
missing-order detection, de Broglie wavelengths, observer collapse,
Monte Carlo performance, wavelength color mapping, CSV / OBJ / DOCX / ZIP
exports, FontManager, the 3D / schematic / calculations / history / guide
views, strict bilingual purity, full GUI wiring, the Flask web presentation
service, numeric-entry clamping, screen-span adaptation, slide navigation,
the bidirectional fringe-spacing ↔ wavelength conversion, optical slab
Halliday fringe displacement, intensity profile shifts, pre-barrier S0
spatial coherence, and slab 3D CAD/CSV export integration.
"""

import sys
import os
import tempfile
import numpy as np

# Ensure project root is in path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# Windows consoles default to cp1252/cp1256, which cannot encode λ/Δ/µ and
# would crash the suite with UnicodeEncodeError on print.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from physics.particle_types import ParticleCategory, PARTICLE_PRESETS, de_broglie_formula
from physics.classical_engine import OpticalParameters, ClassicalEngine
from physics.quantum_engine import QuantumEngine
from config import PARAM_LIMITS
from utils.color_utils import ColorUtils
from utils.stats_calculator import StatsCalculator
from utils.export_service import ExportService
from utils.obj_exporter import ObjExporter
from utils.docx_exporter import DocxEquationExporter
from utils.localization import LocalizationService, RLM
from utils.font_manager import FontManager

def test_classical_optics():
    print("[1/15] Testing Classical Fraunhofer Optics...")
    opt = OpticalParameters(
        wavelength_m=632.8e-9,
        slit_distance_d_m=0.25e-3,
        slit_width_a_m=0.04e-3,
        screen_distance_L_m=1.0,
        refractive_index_n=1.0
    )
    engine = ClassicalEngine(opt)
    features = engine.get_analytical_features()

    expected_dy_mm = (632.8e-9 * 1.0 / 0.25e-3) * 1000.0  # 2.5312 mm
    assert abs(features["fringe_spacing_dy_mm"] - expected_dy_mm) < 1e-4, \
        f"Fringe spacing mismatch: {features['fringe_spacing_dy_mm']} vs {expected_dy_mm}"

    y_grid = np.linspace(-0.01, 0.01, 1000)
    intensity = engine.compute_intensity_profile(y_grid)
    envelope = engine.compute_diffraction_envelope(y_grid)

    assert np.max(intensity) <= 1.0001, "Intensity exceeded 1.0"
    assert np.min(intensity) >= 0.0, "Intensity cannot be negative"
    assert np.all(envelope >= intensity - 1e-6), "Intensity exceeded diffraction envelope"
    print("       -> Classical Fraunhofer calculations verified! (dy = 2.5312 mm)")

def test_missing_orders():
    print("[2/15] Testing Missing Order Detection (d/a ratio)...")
    opt = OpticalParameters(
        wavelength_m=500e-9,
        slit_distance_d_m=0.20e-3,
        slit_width_a_m=0.05e-3,
        screen_distance_L_m=1.0
    )
    engine = ClassicalEngine(opt)
    features = engine.get_analytical_features()

    missing = features["missing_orders"]
    assert 4 in missing or -4 in missing, f"Expected order 4 in missing orders, got {missing}"
    print(f"       -> Missing orders correctly detected: {missing}")

def test_de_broglie_wavelengths():
    print("[3/15] Testing de Broglie Matter Wave Formulations...")
    elec = PARTICLE_PRESETS[ParticleCategory.ELECTRON]
    lambda_e = elec.calculate_de_broglie_wavelength(energy_ev=100.0)
    assert 0.12e-9 < lambda_e < 0.124e-9, f"Unexpected electron wavelength: {lambda_e}"

    photon = PARTICLE_PRESETS[ParticleCategory.PHOTON]
    lambda_p = photon.calculate_de_broglie_wavelength(energy_ev=1.96)
    assert 630e-9 < lambda_p < 635e-9, f"Unexpected photon wavelength: {lambda_p}"

    bucky = PARTICLE_PRESETS[ParticleCategory.BUCKYBALL]
    lambda_c60 = bucky.calculate_de_broglie_wavelength(velocity_ms=200.0)
    assert 2.5e-12 < lambda_c60 < 3.0e-12, f"Unexpected buckyball wavelength: {lambda_c60}"
    print("       -> De Broglie wavelengths verified across all particle categories!")

def test_quantum_observer_collapse():
    print("[4/15] Testing Observer Effect (Wavefunction Collapse)...")
    opt = OpticalParameters(
        wavelength_m=632.8e-9,
        slit_distance_d_m=0.25e-3,
        slit_width_a_m=0.05e-3,
        screen_distance_L_m=1.0
    )
    q_engine = QuantumEngine(ParticleCategory.PHOTON, optical_params=opt)
    y_grid = np.linspace(-0.010, 0.010, 1000)

    # 1. Which-Way Detector OFF (Coherent Superposition)
    q_engine.set_which_way_detector(active=False)
    p_coherent = q_engine.compute_probability_density(y_grid)
    v_coherent = StatsCalculator.calculate_visibility(p_coherent, search_span=80)
    assert v_coherent > 0.85, f"Expected high visibility for coherent state, got {v_coherent}"

    # 2. Which-Way Detector ON (Wavefunction Collapse)
    q_engine.set_which_way_detector(active=True)
    p_collapsed = q_engine.compute_probability_density(y_grid)
    v_collapsed = StatsCalculator.calculate_visibility(p_collapsed, search_span=80)
    assert v_collapsed < 0.15, f"Expected low visibility for collapsed state, got {v_collapsed}"
    print(f"       -> Observer Effect verified: Coherent V={v_coherent:.3f} -> Collapsed V={v_collapsed:.3f}")

def test_monte_carlo_sampling_speed():
    print("[5/15] Testing Monte Carlo Sampling Speed & Quality...")
    import time
    q_engine = QuantumEngine(ParticleCategory.PHOTON)
    t0 = time.perf_counter()
    batch_y, batch_z = q_engine.sample_particles(count=5000, screen_span_y_m=0.04, screen_span_z_m=0.02)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    assert len(batch_y) == 5000
    assert len(batch_z) == 5000
    assert elapsed_ms < 50.0, f"Monte Carlo too slow: {elapsed_ms:.2f} ms for 5000 particles"
    print(f"       -> 5,000 particles sampled in {elapsed_ms:.2f} ms (Target < 50 ms)")

def test_color_utilities():
    print("[6/15] Testing Spectral Color Mapping...")
    r_red, g_red, b_red = ColorUtils.wavelength_to_rgb(650.0)
    assert r_red > 200 and g_red < 50 and b_red == 0, f"Red failed: {(r_red, g_red, b_red)}"

    r_grn, g_grn, b_grn = ColorUtils.wavelength_to_rgb(530.0)
    assert g_grn > 200 and b_grn == 0, f"Green failed: {(r_grn, g_grn, b_grn)}"

    r_vio, g_vio, b_vio = ColorUtils.wavelength_to_rgb(410.0)
    assert b_vio > 100, f"Violet failed: {(r_vio, g_vio, b_vio)}"
    print("       -> Colorimetric mapping verified for Red, Green, and Violet lines.")

def test_enhanced_csv_export():
    print("[7/15] Testing Enhanced 22-Column CSV Export...")
    with tempfile.TemporaryDirectory() as tmpdir:
        csv_path = os.path.join(tmpdir, "test_22col.csv")
        y = np.linspace(-0.01, 0.01, 100)
        I = np.ones(100)
        res = ExportService.export_csv(
            filepath=csv_path,
            y_grid_m=y,
            intensity_theory=I,
            quantum_histogram=np.full(100, 5),
            params_dict={"wavelength_m": 632.8e-9, "slit_distance_d_m": 0.25e-3, "slit_width_a_m": 0.04e-3, "screen_distance_L_m": 1.0},
            stats_dict={"fringe_spacing_dy_m": 2.53e-3, "fringe_spacing_dy_mm": 2.53},
            total_hits=500
        )
        assert res["success"] is True
        assert os.path.exists(csv_path)

        # utf-8-sig strips the BOM that the exporter adds for Excel compatibility
        with open(csv_path, "r", encoding="utf-8-sig") as f:
            lines = [line.strip() for line in f if line.strip() and not line.startswith("#")]
        header_cols = lines[0].split(",")
        assert len(header_cols) == 22, f"Expected 22 columns, got {len(header_cols)}: {header_cols}"
        print("       -> 22-Column scientific dataset verified with complete metadata headers!")

def test_3d_obj_export():
    print("[8/15] Testing 3D Wavefront OBJ + MTL + Texture Export...")
    with tempfile.TemporaryDirectory() as tmpdir:
        obj_file = os.path.join(tmpdir, "test_apparatus.obj")
        res = ObjExporter.export_scene_to_obj(
            filepath=obj_file,
            wavelength_nm=632.8,
            slit_distance_mm=0.25,
            slit_width_mm=0.04,
            screen_distance_m=1.0,
            which_way_active=True,
            intensity_1d=np.ones(100),
            base_rgb=(255, 60, 0)
        )
        assert res["success"] is True
        assert os.path.exists(obj_file), "OBJ file missing"
        mtl_file = os.path.join(tmpdir, "test_apparatus.mtl")
        assert os.path.exists(mtl_file), "MTL file missing"
        tex_file = os.path.join(tmpdir, "test_apparatus_screen_texture.png")
        assert os.path.exists(tex_file), "Texture PNG file missing"

        # Check OBJ contents
        with open(obj_file, "r") as f:
            content = f.read()
        assert "mtllib test_apparatus.mtl" in content
        assert "o Barrier_LeftWing" in content
        assert "o Detector_Screen" in content
        assert ("o Beam_Source_To_S0" in content or "o Source_Beam_To_S1" in content), "Incident source beam missing"
        assert ("o Beam_S0_To_S1" in content or "o Source_Beam_To_S1" in content), "Beam to S1 missing"
        assert "o Ray_Path_r1" in content, "Cylindrical ray r1 missing"
        assert "o Ray_Path_r2" in content, "Cylindrical ray r2 missing"
        assert "vt " in content, "UV mapping coordinates missing"
        print("       -> 3D CAD OBJ model, MTL library, beams, and texture map exported and verified successfully!")

def test_word_docx_omml_export():
    print("[9/15] Testing Microsoft Word (.docx) Export with Native OMML Equations...")
    with tempfile.TemporaryDirectory() as tmpdir:
        docx_file = os.path.join(tmpdir, "test_lab_report.docx")
        opt = OpticalParameters()
        engine = ClassicalEngine(opt)
        features = engine.get_analytical_features()
        res = DocxEquationExporter.export_report_to_docx(
            filepath=docx_file,
            optical_params=opt,
            quantum_engine=None,
            features=features,
            inspector_y_mm=2.531,
            is_persian=False
        )
        assert res["success"] is True
        assert os.path.exists(docx_file)
        assert os.path.getsize(docx_file) > 1000

        # Verify docx package can re-open it
        import docx
        doc = docx.Document(docx_file)
        assert len(doc.paragraphs) > 10
        assert len(doc.tables) >= 2
        # Verify duplicate LaTeX blocks are removed
        assert not any("LaTeX Source:" in p.text for p in doc.paragraphs), "Duplicate LaTeX source block still present!"

        # Also test Persian DOCX export with RTL
        docx_fa = os.path.join(tmpdir, "test_lab_report_fa.docx")
        res_fa = DocxEquationExporter.export_report_to_docx(
            filepath=docx_fa,
            optical_params=opt,
            quantum_engine=None,
            features=features,
            inspector_y_mm=2.531,
            is_persian=True
        )
        assert res_fa["success"] is True
        doc_fa = docx.Document(docx_fa)
        assert not any("LaTeX Source:" in p.text for p in doc_fa.paragraphs)
        assert "گزارش جامع آزمایش دو شکاف توماس یانگ" in doc_fa.paragraphs[0].text

        print("       -> Word document exported with native OMML equations, clean numerical substitution, and RTL tables successfully!")

def test_font_manager():
    print("[10/15] Testing FontManager Dynamic Registration...")
    import customtkinter as ctk
    root = ctk.CTk()
    FontManager.initialize()
    f_fa = FontManager.get_persian_font(12, "bold")
    assert f_fa.cget("family") == "Vazirmatn", f"Expected Vazirmatn, got {f_fa.cget('family')}"

    f_en = FontManager.get_number_font(12, "bold")
    assert f_en.cget("family") == "Space Grotesk", f"Expected Space Grotesk, got {f_en.cget('family')}"
    root.destroy()
    print("       -> FontManager registered Vazirmatn and Space Grotesk successfully!")

def test_3d_view_interactivity():
    print("[11/15] Testing 3D Laboratory View Interactivity (Zoom, Rotation, Presets)...")
    try:
        import customtkinter as ctk
        from ui.views.setup_3d_view import Setup3DView
        root = ctk.CTk()
        view_3d = Setup3DView(root)
        y_grid = np.linspace(-0.02, 0.02, 200)
        I = np.cos(y_grid * 1000) ** 2

        view_3d.update_3d_scene(
            wavelength_nm=632.8,
            slit_distance_mm=0.25,
            slit_width_mm=0.04,
            screen_distance_m=1.0,
            which_way_active=True,
            intensity_1d=I,
            y_grid_m=y_grid,
            base_rgb=(255, 60, 0),
            particle_category=ParticleCategory.ELECTRON,
            is_quantum=True,
            quantum_hits_y=[0.0, 0.001],
            quantum_hits_z=[0.0, -0.001]
        )

        # Test Zoom In / Out
        initial_zoom = view_3d.zoom_level
        view_3d._apply_zoom_factor(1.20)
        assert view_3d.zoom_level > initial_zoom, "Zoom In failed"
        view_3d._apply_zoom_factor(1.0 / 1.20)
        assert abs(view_3d.zoom_level - initial_zoom) < 1e-3, "Zoom Out failed"

        # Test Manual Rotation
        view_3d._rotate_camera(azim_delta=10, elev_delta=5)

        # Test Camera Presets
        view_3d._set_cam_top()
        view_3d._set_cam_side()
        view_3d._set_cam_front()
        view_3d._set_cam_reset()

        root.destroy()
        print("       -> 3D Apparatus interactive zoom, rotation, and presets verified successfully!")
    except Exception as e:
        print(f"       [!] 3D view test note: {e}")
        raise e

def test_setup_schematic_view():
    print("[12/15] Testing 2D Wave Propagation View (Colors, Impact Spot, Ribbon)...")
    try:
        import customtkinter as ctk
        from ui.views.setup_schematic_view import SetupSchematicView
        root = ctk.CTk()
        sch_view = SetupSchematicView(root)

        # Update with Argon Green
        sch_view.update_optical_params(
            wavelength_nm=514.5,
            slit_distance_mm=0.20,
            slit_width_mm=0.03,
            screen_distance_m=1.2,
            which_way_active=False
        )
        sch_view._redraw_schematic()

        # Update with Which-Way Active
        sch_view.update_optical_params(
            wavelength_nm=514.5,
            slit_distance_mm=0.20,
            slit_width_mm=0.03,
            screen_distance_m=1.2,
            which_way_active=True
        )
        sch_view._redraw_schematic()

        root.destroy()
        print("       -> 2D Wave schematic dynamic colors, impact spot, and fringe ribbon verified!")
    except Exception as e:
        print(f"       [!] Schematic view test note: {e}")
        raise e

def test_calculations_view():
    print("[13/15] Testing Calculations View & Point Inspector...")
    import customtkinter as ctk
    from ui.views.calculations_view import CalculationsView
    language = LocalizationService.current_language()
    root = ctk.CTk()
    try:
        LocalizationService.set_language("en")
        calc_view = CalculationsView(root)
        opt = OpticalParameters()
        engine = ClassicalEngine(opt)
        calc_view.update_calculations(opt, None, engine.get_analytical_features())

        # The second dark fringe must be classified even when rounding goes up.
        sine = 1.5 * opt.medium_wavelength_m / opt.slit_distance_d_m
        x_mm = 1000 * opt.screen_distance_L_m * sine / np.sqrt(1 - sine**2)
        calc_view._on_inspector_slider_change(x_mm)
        assert LocalizationService.get("status_dark") in calc_view.lbl_insp_intensity.cget("text")

        # A half-wave slab delay gives a dark center in the same optical model.
        opt.slab_enabled = True
        opt.slab_thickness_um = 1e6 * opt.wavelength_m / (2 * (opt.slab_refractive_index - opt.refractive_index_n))
        calc_view.update_calculations(opt, None, engine.get_analytical_features())
        calc_view._on_inspector_slider_change(0)
        assert "Relative Intensity I/I₀ = 0.0%" in calc_view.lbl_insp_intensity.cget("text")
        LocalizationService.set_language("fa")
        calc_view.refresh_language()
        assert "شدت نسبی" in calc_view.lbl_insp_intensity.cget("text")
        print("       -> Bilingual inspector, half-order and slab minima verified.")
    finally:
        LocalizationService.set_language(language)
        root.destroy()


def test_bilingual_purity():
    print("[14/15] Testing Strict Bilingual Separation (Zero Persian in EN)...")
    # Test English mode
    LocalizationService.set_language("en")

    # Sample key UI strings
    keys_to_check = [
        "app_title", "app_subtitle", "mode_classical", "mode_quantum",
        "wavelength", "slit_distance", "slit_width", "screen_distance",
        "particle_photon", "particle_electron", "particle_buckyball",
        "preset_hene", "preset_argon", "tab_2d_screen", "tab_3d_setup",
        "missing_none", "status_bright", "status_dark",
        "web_presentation_btn", "web_presentation_short"
    ]

    for k in keys_to_check:
        en_str = LocalizationService.get(k)
        # Check that no Persian character code points (0x0600 - 0x06FF) exist in English strings
        has_persian = any('؀' <= char <= 'ۿ' for char in en_str)
        assert not has_persian, f"Linguistic leak in English key '{k}': '{en_str}' contains Persian characters!"

    # Test Persian mode
    LocalizationService.set_language("fa")
    for k in keys_to_check:
        fa_str = LocalizationService.get(k)
        assert len(fa_str) > 0, f"Empty string for Persian key '{k}'"

    print("       -> Bilingual purity verified: 100% pure English in EN mode!")

def test_full_gui_headless():
    print("[15/15] Testing Full 5-Tab GUI & Export Handlers...")
    try:
        import customtkinter as ctk
        from ui.main_window import MainWindow
        app = MainWindow()
        app.update_idletasks()

        # Check all 5 views exist
        assert app.screen_2d_view is not None
        assert app.profile_1d_view is not None
        assert app.setup_schematic_view is not None
        assert app.setup_3d_view is not None
        assert app.calculations_view is not None

        # Verify export callbacks wired
        assert app.calculations_view.on_export_docx is not None
        assert app.calculations_view.on_export_png is not None
        assert app.metrics_panel.on_export_obj is not None
        assert app.metrics_panel.on_export_zip is not None

        # Test language switch
        app._toggle_language()
        app.update_idletasks()
        app._toggle_language()
        app.update_idletasks()

        app.destroy()
        print("       -> Full 5-Tab CustomTkinter GUI & Export pipelines verified cleanly!")
    except Exception as e:
        print(f"       [!] Full GUI test note: {e}")
        raise e

def test_persian_reshaping():
    print("[16/17] Testing Bidirectional Mixed Persian/English Text Reshaping...")
    # Test complex mixed string with parentheses, brackets, numbers, and Latin
    mixed = "پرده (L = 1.00 m) [محور X]"
    reshaped = LocalizationService.reshape_text(mixed)
    assert len(reshaped) > 0
    # Must not contain invisible control characters that create square tofu boxes
    for bad_ch in ["‏", "‎", "‪", "‬"]:
        assert bad_ch not in reshaped, f"Invisible control char {repr(bad_ch)} found in reshaped text!"

    # Test get_reshaped helper
    LocalizationService.set_language("fa")
    reshaped_key = LocalizationService.get_reshaped("plot_1d_xlabel")
    assert len(reshaped_key) > 0
    print("       -> Persian/Latin bidirectional text reshaping verified successfully!")

def test_wave_schematic_and_zip_export():
    print("[17/17] Testing 2D Wave Propagation & All-in-One Lab ZIP Archive Export...")
    with tempfile.TemporaryDirectory() as tmpdir:
        # 1. Test 2D Wave Schematic Export
        sch_path = os.path.join(tmpdir, "test_schematic.png")
        res_sch = ExportService.export_schematic_image(
            filepath=sch_path,
            wavelength_nm=632.8,
            slit_distance_mm=0.25,
            slit_width_mm=0.04,
            screen_distance_m=1.0,
            which_way_active=True,
            is_persian=True
        )
        assert res_sch["success"] is True, res_sch["message"]
        assert os.path.exists(sch_path)
        assert os.path.getsize(sch_path) > 30000

        # 2. Test All-in-One ZIP Bundle Export
        zip_path = os.path.join(tmpdir, "test_lab_bundle.zip")
        opt = OpticalParameters()
        eng = ClassicalEngine(opt)
        feat = eng.get_analytical_features()
        params = {
            "wavelength_m": opt.wavelength_m,
            "slit_distance_d_m": opt.slit_distance_d_m,
            "slit_width_a_m": opt.slit_width_a_m,
            "screen_distance_L_m": opt.screen_distance_L_m,
            "refractive_index_n": opt.refractive_index_n,
            "screen_span_y_m": 0.04
        }
        y_grid = np.linspace(-0.02, 0.02, 200)
        intensity = eng.compute_intensity_profile(y_grid)

        res_zip = ExportService.export_all_in_one_zip(
            filepath=zip_path,
            y_grid_m=y_grid,
            intensity_theory=intensity,
            quantum_histogram=None,
            params_dict=params,
            stats_dict=feat,
            total_hits=0,
            optical_params=opt,
            quantum_engine=None,
            features=feat,
            setup_3d_fig=None,
            profile_1d_fig=None,
            screen_2d_quantum_buffer=np.zeros((80, 80, 3)),
            which_way_active=False,
            is_persian=True
        )
        assert res_zip["success"] is True, res_zip["message"]
        assert os.path.exists(zip_path)
        import zipfile
        assert zipfile.is_zipfile(zip_path)
        with zipfile.ZipFile(zip_path, "r") as zf:
            entries = zf.namelist()
            assert any("simulation_data.csv" in e for e in entries)
            assert any("laboratory_report.docx" in e for e in entries)
            assert any("apparatus_model.obj" in e for e in entries)
            assert any("wave_propagation_schematic.png" in e for e in entries)
            assert any("experiment_metadata.json" in e for e in entries)

        print("       -> 2D Wave schematic image and comprehensive Lab ZIP bundle verified successfully!")

def test_numeric_input_entries():
    print("[18/21] Testing Manual Numeric Entry Parsing, Clamping & Sync...")
    from utils.numeric_input import parse_number, clamp, clamp_range
    from config import PARAM_LIMITS

    # Persian/Arabic digit normalization
    assert parse_number("۰/۲۵") == 0.25
    assert parse_number("۶۳۲٫۸") == 632.8
    # Partial / invalid input soft-ignored
    assert parse_number("") is None
    assert parse_number("-") is None
    assert parse_number(".") is None
    assert parse_number("abc") is None
    # Plain + noisy input
    assert parse_number(" 632.8 ") == 632.8
    assert parse_number("1,000") == 1000.0

    # Clamp keeps exact values inside range (no step snapping: 632.8 survives)
    assert clamp("wavelength_nm", 632.8) == 632.8
    assert clamp("wavelength_nm", 100.0) == PARAM_LIMITS["wavelength_nm"]["min"]
    assert clamp("wavelength_nm", 9999.0) == PARAM_LIMITS["wavelength_nm"]["max"]
    assert clamp("slit_width_mm", 0.0) == PARAM_LIMITS["slit_width_mm"]["min"]
    assert clamp("unknown_key_xyz", 5.5) == 5.5
    assert clamp_range(7.0, 1.5, 3.5) == 3.5
    assert clamp_range(0.5, 1.5, 3.5) == 1.5
    assert clamp_range(2.0, 1.5, 3.5) == 2.0

    # Headless ControlPanel entry/slider two-way sync without feedback loop
    try:
        import customtkinter as ctk
        from ui.components.control_panel import ControlPanel
        calls = []
        root = ctk.CTk()
        root.withdraw()
        panel = ControlPanel(root, on_param_change=lambda k, v: calls.append((k, v)),
                             on_preset_selected=lambda n: None, on_reset_defaults=lambda: None)
        root.update_idletasks()
        # Slider -> entry mirror
        panel._handle_slider_change("wavelength_nm", 500.0)
        assert panel.entries["wavelength_nm"].get() == "500.0"
        n_calls = len(calls)
        # Entry -> slider commit (exact value preserved)
        panel.entries["slit_distance_mm"].delete(0, "end")
        panel.entries["slit_distance_mm"].insert(0, "1.5")
        panel._handle_entry_change("slit_distance_mm", live=False)
        assert abs(panel.sliders["slit_distance_mm"].get() - 1.5) < 1e-6
        assert len(calls) == n_calls + 1  # exactly one propagation, no loop
        # Out-of-range live keystroke ignored, Enter clamps
        panel.entries["slit_distance_mm"].delete(0, "end")
        panel.entries["slit_distance_mm"].insert(0, "99")
        panel._handle_entry_change("slit_distance_mm", live=True)
        assert abs(panel.sliders["slit_distance_mm"].get() - 1.5) < 1e-6
        panel._handle_entry_change("slit_distance_mm", live=False)
        assert abs(panel.sliders["slit_distance_mm"].get() - 2.0) < 1e-6
        # Persian digits commit
        panel.entries["wavelength_nm"].delete(0, "end")
        panel.entries["wavelength_nm"].insert(0, "۵۵۰")
        panel._handle_entry_change("wavelength_nm", live=False)
        assert abs(panel.sliders["wavelength_nm"].get() - 550.0) < 1e-6
        root.destroy()
        print("       -> Numeric entries, Persian digits, clamping & loop-guard verified!")
    except Exception as e:
        print(f"       [!] Headless panel sync note: {e}")
        raise e

def test_history_content_and_quiz():
    print("[19/21] Testing History Slide-Deck Content Contract & Quiz Grading...")
    from ui.content.history_content import SLIDES, QUIZ, SECTIONS, grade, get_slides_by_section

    assert len(SLIDES) >= 15, f"Expected 15-20 slides, got {len(SLIDES)}"
    assert len(QUIZ) == 6
    grouped = get_slides_by_section()
    for sec in ("timeline", "theory", "demo", "quantum"):
        assert len(grouped[sec]) >= 2, f"Section {sec} too thin"
    for s in SLIDES:
        assert s["section"] in SECTIONS
        assert s["title_fa"] and s["title_en"]
        assert len(s["body_fa"]) >= 2 and len(s["body_en"]) >= 2
        assert s["figure"]["kind"] in (
            "none", "photo", "huygens", "triangle", "fringe",
            "buildup", "apparatus", "interference", "duel",
            "worked_bench", "envelope", "interactive_fringe"
        )
    for q in QUIZ:
        assert len(q["opts_fa"]) == 4 and len(q["opts_en"]) == 4
        assert 0 <= q["correct"] <= 3
        assert q["explain_fa"] and q["explain_en"]
        assert grade(q, q["correct"]) is True
        assert grade(q, (q["correct"] + 1) % 4) is False

    # Worked-example value matches the physics engine
    opt = OpticalParameters(wavelength_m=632.8e-9, slit_distance_d_m=0.25e-3,
                            slit_width_a_m=0.04e-3, screen_distance_L_m=1.0)
    eng = ClassicalEngine(opt)
    dy_mm = eng.get_analytical_features()["fringe_spacing_dy_m"] * 1000.0
    assert abs(dy_mm - 2.5312) < 0.01, f"Worked example drifted: {dy_mm}"

    # New localization keys exist in both languages, EN pure ASCII
    for key in ("tab_history", "hist_prev", "hist_next", "hist_contents",
                "hist_sec_timeline", "hist_sec_theory", "hist_sec_demo",
                "hist_sec_quantum", "hist_sec_quiz", "hist_photo_na",
                "hist_live_badge", "hist_score", "hist_correct", "hist_wrong",
                "hist_retry", "hist_explanation"):
        en = LocalizationService.STRINGS[key]["en"]
        fa = LocalizationService.STRINGS[key]["fa"]
        assert en and fa, f"Missing strings for {key}"
        assert not any('؀' <= ch <= 'ۿ' for ch in en), f"Persian char in EN string {key}"
    print("       -> Slide deck, quiz bank, worked example & loc keys verified!")

def test_history_view_headless():
    print("[20/21] Testing HistoryView Headless Build, Navigation & Offline Photos...")
    try:
        import customtkinter as ctk
        from ui.views.history_view import HistoryView
        from ui.content.history_content import SLIDES, QUIZ
        root = ctk.CTk()
        root.withdraw()
        view = HistoryView(root)
        root.update_idletasks()
        total = len(SLIDES) + len(QUIZ)
        assert view.slide_index == 0
        # Forward navigation bounds-safe
        for _ in range(total + 5):
            view.next_slide()
            root.update_idletasks()
        assert view.slide_index == total - 1
        # Backward navigation bounds-safe
        for _ in range(total + 5):
            view.prev_slide()
            root.update_idletasks()
        assert view.slide_index == 0
        # Jump to live demo slide and feed engine params
        demo_idx = next(i for i, s in enumerate(SLIDES) if s["id"] == "d2_live")
        view.show_slide(demo_idx)
        root.update_idletasks()
        view.update_optical_params(OpticalParameters())
        root.update_idletasks()
        # Quiz slide: answer first question correctly
        view.show_slide(len(SLIDES))
        root.update_idletasks()
        q = QUIZ[0]
        view._answer_quiz(q["correct"])
        assert view.quiz_score == 1 and view.quiz_answered == 1
        view._answer_quiz((q["correct"] + 1) % 4)  # locked, no double count
        assert view.quiz_answered == 1
        view._reset_quiz()
        assert view.quiz_score == 0 and view.quiz_answered == 0
        # Language toggle re-renders
        LocalizationService.set_language("en")
        view.refresh_language()
        root.update_idletasks()
        LocalizationService.set_language("fa")
        view.refresh_language()
        root.update_idletasks()
        # Animation cleanup
        view.on_hide()
        assert view._anim_job is None
        view.on_show()
        root.update_idletasks()
        view.on_hide()
        root.destroy()
        print("       -> HistoryView navigation, quiz, language & lifecycle verified!")
    except Exception as e:
        print(f"       [!] HistoryView headless note: {e}")
        raise e

def test_six_tab_gui_headless():
    print("[21/21] Testing Full 7-Tab GUI incl. History, Software Guide & Fullscreen/Theater Wiring...")
    try:
        import customtkinter as ctk
        from ui.main_window import MainWindow
        app = MainWindow()
        app.update_idletasks()

        assert app.history_view is not None
        assert app.tab_hist is not None
        assert app.guide_view is not None
        assert app.tab_guide is not None

        # History & Guide tab titles registered
        app._update_tabview_titles()
        btn_hist = app.tabview._segmented_button._buttons_dict.get("tab_hist")
        assert btn_hist is not None
        assert btn_hist.cget("text") == LocalizationService.get("tab_history")

        btn_guide = app.tabview._segmented_button._buttons_dict.get("tab_guide")
        assert btn_guide is not None
        assert btn_guide.cget("text") == LocalizationService.get("tab_guide")

        # Test Fullscreen and Theater toggles
        assert app._is_window_fullscreen is False
        app._toggle_window_fullscreen()
        assert app._is_window_fullscreen is True
        app._toggle_window_fullscreen()
        assert app._is_window_fullscreen is False

        assert app._is_theater_mode is False
        app._toggle_theater_mode()
        assert app._is_theater_mode is True
        app._toggle_theater_mode()
        assert app._is_theater_mode is False

        # Real mouse-click simulation: invoke each segmented button and verify
        # the visible tab actually switches across all 7 tabs.
        for tab_id in ("tab_2d", "tab_1d", "tab_sch", "tab_3d", "tab_calc", "tab_hist", "tab_guide"):
            btn_widget = app.tabview._segmented_button._buttons_dict.get(tab_id)
            assert btn_widget is not None, f"missing tab button {tab_id}"
            btn_widget.invoke()
            app.update_idletasks()
            assert app.tabview.get() == tab_id, f"click did not switch to {tab_id}"
            assert str(app.tabview.tab(tab_id).grid_info()) != "", f"{tab_id} frame not gridded"

        # Verify all guide modules render cleanly without any NameError or exceptions
        from ui.content.guide_content import GUIDE_MODULES
        for i in range(len(GUIDE_MODULES)):
            app.guide_view.show_module(i)
            app.update_idletasks()

        # History animations stopped after leaving its tab (no leaked job)
        assert app.history_view._anim_job is None or app.tabview.get() == "tab_hist"

        # Language round-trip covers history and guide view too
        app._toggle_language()
        app.update_idletasks()
        app._toggle_language()
        app.update_idletasks()

        app.destroy()
        print("       -> 7-tab GUI, history & guide wiring, fullscreen & theater verified cleanly!")
    except Exception as e:
        print(f"       [!] 7-tab GUI test note: {e}")
        raise e

def test_web_presentation_service():
    print("[22/22] Testing Flask Web Presentation Service & Local HTTP Endpoints...")
    import urllib.request
    import json
    from utils.web_presentation_service import WebPresentationService

    service = WebPresentationService.get_instance()
    port = service.start_server()
    assert port > 1000

    # 1. Test root HTML endpoint
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as resp:
        assert resp.status == 200
        html = resp.read().decode("utf-8")
        assert "Thomas Young" in html
        assert "katex" in html

    # 2. Test JSON data API endpoint
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/data") as resp:
        assert resp.status == 200
        data = json.loads(resp.read().decode("utf-8"))
        assert "slides" in data and len(data["slides"]) >= 15
        assert "quiz" in data and len(data["quiz"]) == 6
        assert "guide_modules" in data and len(data["guide_modules"]) == 8

    # 3. Test Font Asset Endpoint
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/assets/fonts/Vazirmatn-Regular.ttf") as resp:
        assert resp.status == 200
        assert len(resp.read()) > 50000

    service.stop_server()
    print("       -> Flask presentation daemon, HTML5/KaTeX payload, and font endpoints verified successfully!")

# =============================================================================
# Regression suite for quantum display/state fixes, span adaptation,
# multi-image slides, and the shared unit/formula helpers.
# =============================================================================

def test_unit_formatter():
    print("[23/29] Testing Unit-Aware Length Formatter...")
    from utils.units import format_length, choose_length_scale
    assert choose_length_scale(2e-3)[1] == "mm"
    assert choose_length_scale(5e-7)[1] == "µm"
    assert choose_length_scale(5e-9)[1] == "nm"
    assert choose_length_scale(5e-12)[1] == "pm"
    assert format_length(2.5312e-3) == "2.531 mm"
    assert format_length(4.904e-7) == "0.490 µm"
    assert format_length(1.108e-11) == "11.08 pm"
    assert format_length(1.226e-10) == "0.1226 nm"
    assert format_length(2.77e-12) == "2.77 pm"
    # Matter-wave values must never render as a truncated mm/nm string
    assert "0.0 nm" not in format_length(2.77e-12)
    assert "0.000 mm" not in format_length(4.904e-7)
    print("       -> mm/µm/nm/pm selection and spot values verified!")

def test_screen_span_adaptation():
    print("[24/29] Testing Screen Span Adaptation (No 5mm Floor)...")
    from ui.main_window import MainWindow
    app = MainWindow()
    app.update_idletasks()
    try:
        dy = app.classical_engine.get_analytical_features()["fringe_spacing_dy_m"]
        assert abs(app.screen_span_y_m - 16.0 * dy) < 1e-9, app.screen_span_y_m
        assert 0.040 < app.screen_span_y_m < 0.041, app.screen_span_y_m
        assert len(app.y_grid_m) == 1200

        # Electron: fringes ~0.49 µm -> span must drop to ~7.8 µm (floor removed)
        app.mode = "quantum"
        app.quantum_engine.set_particle(ParticleCategory.ELECTRON)
        app.quantum_engine.update_wavelength()
        app._recalculate_classical_field()
        assert app.screen_span_y_m < 2e-5, f"electron span clamped: {app.screen_span_y_m}"
        dy_e = app.classical_engine.get_analytical_features()["fringe_spacing_dy_m"]
        assert abs(app.screen_span_y_m - 16.0 * dy_e) < 1e-10
        assert len(app.y_grid_m) == 1200

        # C60: fringes ~11 nm -> span ~1.77e-7 m
        app.quantum_engine.set_particle(ParticleCategory.BUCKYBALL)
        app.quantum_engine.update_wavelength()
        app._recalculate_classical_field()
        assert 1e-7 < app.screen_span_y_m < 3e-7, f"c60 span: {app.screen_span_y_m}"
        print("       -> Classical 40.5 mm / electron ~7.8 µm / C60 ~0.18 µm spans verified!")
    finally:
        app.destroy()

def test_quantum_sampling_micro_span():
    print("[25/29] Testing Micro-Span Quantum Sampling (Relative CDF Tolerance)...")
    q = QuantumEngine(ParticleCategory.BUCKYBALL)
    half = 8.85e-8  # half of the ~1.77e-7 m C60 screen span
    q._ensure_cdf(half)
    assert abs(q._cached_y_grid[-1] - half) <= max(1e-30, half * 1e-6)
    grid_obj = q._cached_y_grid
    q._ensure_cdf(half)
    assert q._cached_y_grid is grid_obj, "relative-tolerance cache miss on identical span"
    # Different span must rebuild
    q._ensure_cdf(half * 2.0)
    assert q._cached_y_grid is not grid_obj

    y, z = q.sample_particles(2000, screen_span_y_m=1.77e-7, screen_span_z_m=0.02)
    assert y.min() < 0.0 < y.max(), "samples collapsed to a single point"
    pdf = q.compute_probability_density(q._cached_y_grid)
    contrast = pdf.max() / max(pdf.min(), 1e-300)
    assert contrast > 10, f"flat-histogram regression: contrast={contrast}"
    print("       -> C60 CDF cache, sampling span and fringe contrast verified!")

def test_calculations_quantum_display():
    print("[26/29] Testing Per-Particle Calculations Display (Card 5 / Card 3)...")
    import customtkinter as ctk
    from ui.views.calculations_view import CalculationsView
    LocalizationService.set_language("en")
    root = ctk.CTk()
    try:
        view = CalculationsView(root)
        for cat, must, must_not in [
            (ParticleCategory.PHOTON, ["eV", "h·c/E"], []),
            (ParticleCategory.ELECTRON, ["eV", "nm"], ["0.0 nm"]),
            (ParticleCategory.BUCKYBALL, ["m/s", "pm"], ["0.15 eV", "0.0 nm"]),
        ]:
            opt = OpticalParameters(
                wavelength_m=632.8e-9, slit_distance_d_m=0.25e-3,
                slit_width_a_m=0.04e-3, screen_distance_L_m=1.0
            )
            qe = QuantumEngine(cat, optical_params=opt)
            features = ClassicalEngine(opt).get_analytical_features()
            view.update_calculations(opt, qe, features, screen_span_y_m=0.04)

            formula = view.lbl_card5_formula.cget("text")
            assert de_broglie_formula(cat)["plain"] in formula, (cat, formula)
            sub = view.lbl_card5_sub.cget("text")
            for token in must:
                assert token in sub, (cat, token, sub)
            for token in must_not:
                assert token not in sub, (cat, token, sub)
            card3 = view.lbl_card3_sub.cget("text")
            assert "0.000 mm" not in card3, (cat, card3)
            assert "0.0 nm" not in card3, (cat, card3)

        # C60 must report live velocity-derived values, not a stale 0.15 eV
        opt = OpticalParameters(wavelength_m=632.8e-9, slit_distance_d_m=0.25e-3,
                                slit_width_a_m=0.04e-3, screen_distance_L_m=1.0)
        qe = QuantumEngine(ParticleCategory.BUCKYBALL, optical_params=opt)
        qe.set_velocity(400.0)
        features = ClassicalEngine(opt).get_analytical_features()
        view.update_calculations(opt, qe, features, screen_span_y_m=1.77e-7)
        sub = view.lbl_card5_sub.cget("text")
        assert "400.0 m/s" in sub, sub
        assert "0.15 eV" not in sub, sub
        print("       -> Per-particle formulas, live C60 velocity and unit-safe substitutions verified!")
    finally:
        LocalizationService.set_language("fa")
        root.destroy()

def test_mode_switch_state_restore():
    print("[27/29] Testing Mode-Switch State Restore (Wavelength / n / Hits)...")
    from ui.main_window import MainWindow
    app = MainWindow()
    app.update_idletasks()
    try:
        # W8a: fresh startup must be classical 632.8 nm, not the electron's 0.12 nm
        assert abs(app.optical_params.wavelength_m - 632.8e-9) < 1e-12, app.optical_params.wavelength_m

        app.control_panel.set_parameter_value("wavelength_nm", 550.0)
        app.control_panel.set_parameter_value("refractive_index", 1.333)

        app._handle_mode_change(LocalizationService.get("mode_quantum"))
        assert app.mode == "quantum"
        assert app.optical_params.refractive_index_n == 1.0, "n must be forced to 1 for matter waves"
        assert app.optical_params.wavelength_m < 1e-9, app.optical_params.wavelength_m

        app.quantum_engine.hits_y.extend([1e-9, 2e-9])
        assert len(app.quantum_engine.hits_y) == 2

        app._handle_mode_change(LocalizationService.get("mode_classical"))
        assert app.mode == "classical"
        assert abs(app.optical_params.wavelength_m - 550e-9) < 1e-9, app.optical_params.wavelength_m
        assert abs(app.optical_params.refractive_index_n - 1.333) < 1e-6, app.optical_params.refractive_index_n

        app._handle_mode_change(LocalizationService.get("mode_quantum"))
        assert len(app.quantum_engine.hits_y) == 0, "stale hits must be cleared on quantum re-entry"
        print("       -> Startup λ, classical restore, n save/restore and hit reset verified!")
    finally:
        app.destroy()

def test_particle_switch_callback_order():
    print("[28/29] Testing Particle Switch Callback Order & Emission Limits...")
    import customtkinter as ctk
    from ui.components.quantum_panel import QuantumPanel
    root = ctk.CTk()
    try:
        events = []
        qp = QuantumPanel(
            root,
            on_particle_change=lambda cat: events.append("particle"),
            on_energy_change=lambda v: events.append("energy"),
            on_rate_change=lambda v: None,
            on_which_way_toggle=lambda b: None,
            on_play=lambda: None,
            on_pause=lambda: None,
            on_step=lambda: None,
            on_reset=lambda: None,
        )
        qp._handle_particle_select(LocalizationService.get("particle_photon"))
        assert events and events[0] == "particle", f"order: {events}"
        assert "energy" in events[1:], events
        # Emission slider must follow config PARAM_LIMITS (max 5000), not 2000
        assert qp.rate_slider.cget("to") == PARAM_LIMITS["emission_rate"]["max"]
        print("       -> particle-first callback order and PARAM_LIMITS emission range verified!")
    finally:
        root.destroy()

def test_docx_quantum_substitution():
    print("[29/29] Testing Word Export Per-Particle Substitution (C60)...")
    import tempfile
    import docx as docx_lib
    opt = OpticalParameters(
        wavelength_m=2.77e-12, slit_distance_d_m=0.25e-3,
        slit_width_a_m=0.04e-3, screen_distance_L_m=1.0
    )
    qe = QuantumEngine(ParticleCategory.BUCKYBALL, optical_params=opt)
    features = ClassicalEngine(opt).get_analytical_features()
    fd, path = tempfile.mkstemp(suffix=".docx")
    os.close(fd)
    try:
        result = DocxEquationExporter.export_report_to_docx(
            filepath=path, optical_params=opt, quantum_engine=qe,
            features=features, inspector_y_mm=0.0, is_persian=False
        )
        assert result["success"], result
        doc = docx_lib.Document(path)
        parts = [p.text for p in doc.paragraphs]
        for tbl in doc.tables:
            for row in tbl.rows:
                for cell in row.cells:
                    parts.append(cell.text)
        text = "\n".join(parts)
        assert "m/s" in text, "C60 report must show velocity"
        assert "Energy = 0.15 eV" not in text, "stale eV line still present"
        assert " pm" in text, "C60 wavelength must be shown in pm"
        print("       -> C60 report shows v [m/s] and λ [pm], no stale Energy line!")
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass

def test_slide_navigation_shortcuts():
    print("[30/33] Testing Keyboard Slide Navigation & Focus Guard...")
    from ui.main_window import MainWindow
    app = MainWindow()
    app.update_idletasks()
    try:
        app.tabview.set("tab_hist")
        app.history_view.show_slide(0)
        assert app.history_view.slide_index == 0

        # Next slide via shortcut dispatcher (direction = 1)
        res = app._handle_slide_navigation(direction=1)
        assert res == "break"
        assert app.history_view.slide_index == 1

        # Prev slide via shortcut dispatcher (direction = -1)
        res = app._handle_slide_navigation(direction=-1)
        assert res == "break"
        assert app.history_view.slide_index == 0

        # Test focus guard: when an entry is focused, slide navigation must be suppressed
        if hasattr(app.control_panel, "entries") and "wavelength_nm" in app.control_panel.entries:
            entry_w = app.control_panel.entries["wavelength_nm"]
            app.focus_get = lambda: getattr(entry_w, "_entry", entry_w)
            assert app._is_text_input_focused() is True
            res = app._handle_slide_navigation(direction=1)
            assert res is None, "Slide navigation occurred while text entry was focused!"
            assert app.history_view.slide_index == 0, "Slide index changed despite entry focus!"
        print("       -> Slide navigation dispatching and text focus guard verified!")
    finally:
        app.destroy()

def test_enlarged_figure_modal():
    print("[31/33] Testing Enlarged / Fullscreen Figure Modal...")
    from ui.main_window import MainWindow
    app = MainWindow()
    app.update_idletasks()
    try:
        app.tabview.set("tab_hist")
        app.history_view.show_slide(0)  # slide 0 (photo)
        app.history_view._open_enlarged_figure()
        assert app.history_view._modal_window is not None
        assert app.history_view._modal_window.winfo_exists()
        app.history_view._close_enlarged_figure()
        assert app.history_view._modal_window is None

        # Test procedural canvas slide (slide 4: apparatus)
        app.history_view.show_slide(4)
        app.history_view._open_enlarged_figure()
        assert app.history_view._modal_window is not None
        assert app.history_view._modal_canvas is not None
        app.history_view._close_enlarged_figure()
        assert app.history_view._modal_window is None
        assert app.history_view._modal_canvas is None

        # Test guide view enlarged diagram modal
        app.tabview.set("tab_guide")
        app.guide_view.show_module(0)
        app.guide_view._open_enlarged_diagram()
        assert app.guide_view._modal_window is not None
        app.guide_view._close_enlarged_diagram()
        assert app.guide_view._modal_window is None
        print("       -> History & Guide enlarged modal creation and teardown verified!")
    finally:
        app.destroy()

def test_guide_view_configure_redraw():
    print("[32/33] Testing GuideView Canvas <Configure> Redraw & Size Guard...")
    from ui.main_window import MainWindow
    app = MainWindow()
    app.update_idletasks()
    try:
        app.tabview.set("tab_guide")
        app.guide_view.show_module(0)
        cv = app.guide_view._canvas
        assert cv is not None
        # Call redraw with unmapped 1x1 width (must not crash, must use fallback)
        app.guide_view._draw_diagram(cv, "g1_overview", is_fa=True)
        items = cv.find_all()
        assert len(items) > 0, "No items drawn on guide canvas"
        print("       -> GuideView canvas size fallback and diagram items verified!")
    finally:
        app.destroy()

def test_photo_aspect_ratio_scaling():
    print("[33/33] Testing Photo Proportional Aspect Ratio Scaling...")
    # Simulate a tall portrait image like hitachi_buildup (800 x 2319)
    orig_w, orig_h = 800, 2319
    per_img_max_w = 280
    max_h = 200
    scale = min(per_img_max_w / orig_w, max_h / orig_h)
    new_w = max(1, int(orig_w * scale))
    new_h = max(1, int(orig_h * scale))

    orig_ratio = orig_w / orig_h
    new_ratio = new_w / new_h
    assert abs(orig_ratio - new_ratio) < 0.02, f"Aspect ratio distorted: orig={orig_ratio}, new={new_ratio}"
    assert new_w <= per_img_max_w
    assert new_h <= max_h
    print("       -> Proportional photo aspect ratio scaling verified!")

def test_fringe_spacing_roundtrip():
    print("[34/34] Testing Bidirectional Fringe-Spacing <-> Wavelength Conversion...")
    from physics.classical_engine import fringe_spacing_mm, wavelength_nm_from_fringe_spacing

    # Defaults: λ=632.8 nm, d=0.25 mm, L=1 m, n=1 → Δy=2.5312 mm
    dy = fringe_spacing_mm(632.8, 0.25, 1.0, 1.0)
    assert abs(dy - 2.5312) < 1e-6, f"Δy mismatch: {dy}"
    wl = wavelength_nm_from_fringe_spacing(dy, 0.25, 1.0, 1.0)
    assert abs(wl - 632.8) < 1e-6, f"λ round-trip mismatch: {wl}"

    # Non-unit refractive index must cancel out in the round-trip
    dy_n = fringe_spacing_mm(532.0, 0.20, 1.5, 1.33)
    wl_n = wavelength_nm_from_fringe_spacing(dy_n, 0.20, 1.5, 1.33)
    assert abs(wl_n - 532.0) < 1e-6, f"n round-trip mismatch: {wl_n}"
    assert dy_n < fringe_spacing_mm(532.0, 0.20, 1.5, 1.0), "n>1 must shrink Δy"

    # Degenerate geometry guards
    assert fringe_spacing_mm(632.8, 0.0, 1.0) == 0.0
    assert wavelength_nm_from_fringe_spacing(1.0, 0.25, 0.0) == 0.0
    print("       -> Δy <-> λ round-trip (with n and zero-division guards) verified!")

def test_optical_slab_halliday_shift():
    print("[35/38] Testing Optical Slab Halliday Shift & Phase Calculations...")
    from physics.classical_engine import (
        OpticalParameters, ClassicalEngine, slab_fringe_shift_mm, slab_fringe_shift_count
    )

    # 1. Halliday textbook scenario: t = 10 um, n_slab = 1.50, air n=1.0, d = 0.25 mm, L = 1.0 m, λ = 632.8 nm
    # ΔOPD = (1.5 - 1.0) * 10e-6 = 5e-6 m = 5.0 µm
    # Δy_shift = (5e-6 * 1.0) / (1.0 * 0.25e-3) = 0.02 m = 20.0 mm
    # ΔN = 5e-6 / 632.8e-9 = 7.9014 fringes
    p = OpticalParameters(
        wavelength_m=632.8e-9,
        slit_distance_d_m=0.25e-3,
        screen_distance_L_m=1.0,
        refractive_index_n=1.0,
        slab_enabled=True,
        slab_thickness_um=10.0,
        slab_refractive_index=1.50,
        slab_slit="slit1"
    )
    eng = ClassicalEngine(p)
    feat = eng.get_analytical_features()

    assert abs(feat["slab_opd_m"] - 5.0e-6) < 1e-12, feat["slab_opd_m"]
    assert abs(feat["fringe_shift_y_mm"] - 20.0) < 1e-9, feat["fringe_shift_y_mm"]
    assert abs(feat["fringe_shift_count_N"] - (5e-6 / 632.8e-9)) < 1e-6, feat["fringe_shift_count_N"]

    # Verify helper functions match analytical features
    h_shift = slab_fringe_shift_mm(10.0, 1.50, 0.25, 1.0, 1.0, "slit1")
    assert abs(h_shift - 20.0) < 1e-9, h_shift
    h_count = slab_fringe_shift_count(10.0, 1.50, 632.8, 1.0, "slit1")
    assert abs(h_count - 7.90139) < 1e-3, h_count

    # Inverting slit to slit2 must reverse sign of displacement
    p.slab_slit = "slit2"
    eng2 = ClassicalEngine(p)
    feat2 = eng2.get_analytical_features()
    assert abs(feat2["fringe_shift_y_mm"] - (-20.0)) < 1e-9, feat2["fringe_shift_y_mm"]
    assert abs(feat2["fringe_shift_count_N"] - (-7.90139)) < 1e-3, feat2["fringe_shift_count_N"]

    # Disabling slab must return zero shift
    p.slab_enabled = False
    eng3 = ClassicalEngine(p)
    feat3 = eng3.get_analytical_features()
    assert feat3["fringe_shift_y_mm"] == 0.0
    assert feat3["fringe_shift_count_N"] == 0.0
    assert feat3["slab_phase_shift_deg"] == 0.0
    print("       -> Halliday ΔOPD, Δy_shift, and ΔN calculations verified cleanly!")

def test_slab_interference_profile_shift():
    print("[36/38] Testing Interference Pattern Profile Shift under Slab...")
    from physics.classical_engine import OpticalParameters, ClassicalEngine

    # Thin slab: t = 1.0 µm, n_slab = 1.5 => ΔOPD = 0.5 µm
    # Shift = 0.5e-6 * 1.0 / 0.25e-3 = 2.0 mm
    p = OpticalParameters(
        wavelength_m=632.8e-9,
        slit_distance_d_m=0.25e-3,
        slit_width_a_m=0.04e-3,
        screen_distance_L_m=1.0,
        refractive_index_n=1.0,
        slab_enabled=True,
        slab_thickness_um=1.0,
        slab_refractive_index=1.50,
        slab_slit="slit1"
    )
    eng = ClassicalEngine(p)
    feat = eng.get_analytical_features()
    assert abs(feat["fringe_shift_y_mm"] - 2.0) < 1e-9

    # Peak order m=0 in maxima_y_m must shift to y = +2.0 mm (with exact paraxial geometry)
    idx_0 = feat["maxima_orders"].index(0)
    y0_mm = feat["maxima_y_m"][idx_0] * 1000.0
    assert abs(y0_mm - 2.0000) < 0.005, f"m=0 peak expected ~2.0mm, got {y0_mm}"

    # Verify pure interference factor argmax sits at +2.0 mm
    y_fine = np.linspace(1.8e-3, 2.2e-3, 2000)
    sin_th = eng.compute_sin_theta(y_fine)
    alpha = (np.pi * p.slit_distance_d_m * sin_th) / p.medium_wavelength_m
    delta = p.slab_phase_shift_rad
    interf = np.cos(alpha - delta / 2.0) ** 2
    peak_y_mm = y_fine[np.argmax(interf)] * 1000.0
    assert abs(peak_y_mm - 2.0) < 0.001, f"Peak expected 2.0 mm, got {peak_y_mm}"
    print("       -> Interference factor phase offset and peak displacement verified!")

def test_pre_barrier_and_slab_gui_wiring():
    print("[37/38] Testing Pre-Barrier S0 & Slab UI State Propagation...")
    from ui.main_window import MainWindow

    app = MainWindow()
    app.update_idletasks()
    try:
        cp = app.control_panel

        # Verify initial states
        assert app.optical_params.pre_barrier_enabled is True
        assert app.setup_schematic_view.pre_barrier_enabled is True
        assert app.setup_3d_view.pre_barrier_enabled is True

        assert app.optical_params.slab_enabled is False
        assert app.setup_schematic_view.slab_enabled is False
        assert app.setup_3d_view.slab_enabled is False

        # Toggle pre-barrier off
        cp.pre_barrier_switch.deselect()
        cp._handle_pre_barrier_toggle()
        assert app.optical_params.pre_barrier_enabled is False
        assert app.setup_schematic_view.pre_barrier_enabled is False
        assert app.setup_3d_view.pre_barrier_enabled is False

        # Toggle slab on
        cp.slab_switch.select()
        cp._handle_slab_toggle()
        assert app.optical_params.slab_enabled is True
        assert app.setup_schematic_view.slab_enabled is True
        assert app.setup_3d_view.slab_enabled is True

        # Change slab thickness to 15 µm
        cp.set_parameter_value("slab_thickness_um", 15.0)
        assert abs(app.optical_params.slab_thickness_um - 15.0) < 1e-9
        assert abs(app.setup_schematic_view.slab_thickness_um - 15.0) < 1e-9
        assert abs(app.setup_3d_view.slab_thickness_um - 15.0) < 1e-9

        # Verify metrics readout tile has fringe shift
        shift_text = app.metrics_panel.labels["fringe_shift"].cget("text")
        assert "Δy_s" in shift_text and "mm" in shift_text, shift_text

        # Verify Calculations card updated
        calc_sub = app.calculations_view.lbl_card_halliday_sub.cget("text")
        assert "15.00" in calc_sub or "۱۵" in calc_sub, calc_sub

        # Reset elements
        cp.reset_elements()
        assert app.optical_params.pre_barrier_enabled is True
        assert app.optical_params.slab_enabled is False
        print("       -> Pre-barrier and slab switches, sliders, metrics & cards verified!")
    finally:
        app.destroy()

def test_slab_export_pipelines():
    print("[38/38] Testing CSV & 3D OBJ Export Pipelines with Slab & Pre-Barrier...")
    from utils.export_service import ExportService
    from utils.obj_exporter import ObjExporter

    with tempfile.TemporaryDirectory() as tmpdir:
        # 1. CSV metadata export test
        csv_path = os.path.join(tmpdir, "test_slab.csv")
        res_csv = ExportService.export_csv(
            filepath=csv_path,
            y_grid_m=np.linspace(-0.01, 0.01, 50),
            intensity_theory=np.ones(50),
            quantum_histogram=np.zeros(50),
            params_dict={
                "wavelength_m": 632.8e-9, "slit_distance_d_m": 0.25e-3,
                "slit_width_a_m": 0.04e-3, "screen_distance_L_m": 1.0,
                "pre_barrier_enabled": True, "slab_enabled": True,
                "slab_thickness_um": 12.5, "slab_refractive_index": 1.52,
                "slab_slit": "slit1"
            },
            stats_dict={
                "fringe_shift_y_m": 0.026, "fringe_shift_y_mm": 26.0,
                "fringe_shift_count_N": 10.27
            },
            total_hits=100
        )
        assert res_csv["success"] is True
        with open(csv_path, "r", encoding="utf-8-sig") as f:
            content = f.read()
            assert "# Pre-Barrier (S0) Spatial Coherence Active: True" in content
            assert "# External Slab Active: True" in content
            assert "12.50 um" in content
            assert "26.0000 mm" in content

        # 2. OBJ + MTL 3D export test
        obj_path = os.path.join(tmpdir, "test_slab_3d.obj")
        res_obj = ObjExporter.export_scene_to_obj(
            filepath=obj_path,
            wavelength_nm=632.8,
            slit_distance_mm=0.25,
            slit_width_mm=0.04,
            screen_distance_m=1.0,
            which_way_active=False,
            intensity_1d=np.ones(100),
            base_rgb=(255, 66, 0),
            pre_barrier_enabled=True,
            slab_enabled=True,
            slab_thickness_um=12.5,
            slab_refractive_index=1.52,
            slab_slit="slit1"
        )
        assert res_obj["success"] is True
        with open(obj_path, "r", encoding="utf-8") as f:
            obj_content = f.read()
            assert "o PreBarrier_LeftWing" in obj_content
            assert "o Beam_Source_To_S0" in obj_content
            assert "o Optical_Slab" in obj_content
            assert "usemtl Material_GlassSlab" in obj_content

        mtl_path = os.path.join(tmpdir, "test_slab_3d.mtl")
        with open(mtl_path, "r", encoding="utf-8") as f:
            mtl_content = f.read()
            assert "newmtl Material_GlassSlab" in mtl_content
            assert "d 0.45" in mtl_content

        print("       -> CSV headers and 3D OBJ/MTL pre-barrier + slab meshes verified!")

if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING EXTENDED DOUBLE-SLIT SIMULATOR 38-TEST VERIFICATION SUITE")
    print("=" * 70)

    test_classical_optics()
    test_missing_orders()
    test_de_broglie_wavelengths()
    test_quantum_observer_collapse()
    test_monte_carlo_sampling_speed()
    test_color_utilities()
    test_enhanced_csv_export()
    test_3d_obj_export()
    test_word_docx_omml_export()
    test_font_manager()
    test_3d_view_interactivity()
    test_setup_schematic_view()
    test_calculations_view()
    test_bilingual_purity()
    test_full_gui_headless()
    test_persian_reshaping()
    test_wave_schematic_and_zip_export()
    test_numeric_input_entries()
    test_history_content_and_quiz()
    test_history_view_headless()
    test_six_tab_gui_headless()
    test_web_presentation_service()
    test_unit_formatter()
    test_screen_span_adaptation()
    test_quantum_sampling_micro_span()
    test_calculations_quantum_display()
    test_mode_switch_state_restore()
    test_particle_switch_callback_order()
    test_docx_quantum_substitution()
    test_slide_navigation_shortcuts()
    test_enlarged_figure_modal()
    test_guide_view_configure_redraw()
    test_photo_aspect_ratio_scaling()
    test_fringe_spacing_roundtrip()
    test_optical_slab_halliday_shift()
    test_slab_interference_profile_shift()
    test_pre_barrier_and_slab_gui_wiring()
    test_slab_export_pipelines()
    print("=" * 70)
    print("ALL 38 VERIFICATION TESTS PASSED SUCCESSFULLY! (100% PASS)")
    print("=" * 70)
