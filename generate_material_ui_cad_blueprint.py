"""
Master CAD Blueprint Generator: 3D Cinematic UI Dashboard Material Architecture & Spatial Optics V4.0
Candidate: Aniket | QA & Architecture: Mr. Panda | Cognevance Technologies
Generates an ultra-dense, authentic 3D Material Engineering CAD Blueprint.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os

def create_ui_material_cad_blueprint():
    # 16:9 4K High Resolution Canvas (19.2 x 10.8 inches @ 200 DPI = 3840 x 2160)
    fig, ax = plt.subplots(figsize=(19.2, 10.8), dpi=200)
    fig.patch.set_facecolor('#030c1d')
    ax.set_facecolor('#030c1d')
    ax.set_xlim(0, 1920)
    ax.set_ylim(1080, 0) # Inverted Y for standard engineering CAD orientation
    ax.axis('off')

    # 1. Ultra-Fine Engineering Blueprint Grid
    for x in range(0, 1921, 20):
        lw = 0.5 if x % 100 == 0 else 0.15
        alpha = 0.35 if x % 100 == 0 else 0.12
        color = '#00f5ff' if x % 100 == 0 else '#0b2b52'
        ax.plot([x, x], [0, 1080], color=color, linewidth=lw, alpha=alpha, zorder=1)
    for y in range(0, 1081, 20):
        lw = 0.5 if y % 100 == 0 else 0.15
        alpha = 0.35 if y % 100 == 0 else 0.12
        color = '#00f5ff' if y % 100 == 0 else '#0b2b52'
        ax.plot([0, 1920], [y, y], color=color, linewidth=lw, alpha=alpha, zorder=1)

    # 2. Outer CAD Border Frame & Coordinate Zones
    bm = 16
    im = 24
    ax.plot([bm, 1920 - bm, 1920 - bm, bm, bm],
            [bm, bm, 1080 - bm, 1080 - bm, bm],
            color='#00f5ff', linewidth=1.8, zorder=2)
    ax.plot([im, 1920 - im, 1920 - im, im, im],
            [im, im, 1080 - im, 1080 - im, im],
            color='#00f5ff', linewidth=0.8, alpha=0.7, zorder=2)

    # Ruler ticks
    for x in range(bm, 1920 - bm + 1, 10):
        h = 5 if x % 50 == 0 else (3 if x % 20 == 0 else 1.5)
        ax.plot([x, x], [bm, bm + h], color='#00f5ff', linewidth=0.5, alpha=0.8)
        ax.plot([x, x], [1080 - bm, 1080 - bm - h], color='#00f5ff', linewidth=0.5, alpha=0.8)
    for y in range(bm, 1080 - bm + 1, 10):
        w = 5 if y % 50 == 0 else (3 if y % 20 == 0 else 1.5)
        ax.plot([bm, bm + w], [y, y], color='#00f5ff', linewidth=0.5, alpha=0.8)
        ax.plot([1920 - bm, 1920 - bm - w], [y, y], color='#00f5ff', linewidth=0.5, alpha=0.8)

    # Zone Labels (A-L, 1-10)
    cols = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L']
    step_x = (1920 - 2 * bm) / len(cols)
    for i, c in enumerate(cols):
        cx = bm + (i + 0.5) * step_x
        ax.text(cx, 11, c, color='#00f5ff', fontsize=7, family='monospace', ha='center', va='center')
        ax.text(cx, 1069, c, color='#00f5ff', fontsize=7, family='monospace', ha='center', va='center')
    rows = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
    step_y = (1080 - 2 * bm) / len(rows)
    for j, r in enumerate(rows):
        cy = bm + (j + 0.5) * step_y
        ax.text(10, cy, r, color='#00f5ff', fontsize=7, family='monospace', ha='center', va='center')
        ax.text(1910, cy, r, color='#00f5ff', fontsize=7, family='monospace', ha='center', va='center')

    # Dimension Helper
    def dim_line(x1, y1, x2, y2, text, offset=10, is_vert=False, color='#38bdf8', fs=7.0):
        if is_vert:
            ax.annotate('', xy=(x1, y1), xytext=(x1, y2),
                        arrowprops=dict(arrowstyle='<->', color=color, lw=0.7))
            ax.text(x1 - offset, (y1 + y2) / 2, text, color=color, fontsize=fs,
                    family='monospace', rotation=90, ha='center', va='center')
        else:
            ax.annotate('', xy=(x1, y1), xytext=(x2, y1),
                        arrowprops=dict(arrowstyle='<->', color=color, lw=0.7))
            ax.text((x1 + x2) / 2, y1 - offset, text, color=color, fontsize=fs,
                    family='monospace', ha='center', va='center')

    # =========================================================================
    # CENTERPIECE: 3D CYLINDRICAL CURVED SPATIAL UI DASHBOARD & MATERIAL LAYERS
    # Perspective projection of a 3-wing cockpit dashboard:
    # Left Wing (-35 deg), Center Visor (0 deg), Right Flight Deck (+35 deg)
    # =========================================================================
    center_x = 940
    center_y = 530

    # Center Polar Protractor Guide Rings
    for r_guide in [140, 220, 310, 400]:
        circ = plt.Circle((center_x, center_y), r_guide, color='#00f5ff', fill=False,
                          lw=0.6, ls=':', alpha=0.35, zorder=2)
        ax.add_patch(circ)
    for ang in range(0, 360, 30):
        arad = np.radians(ang)
        ax.plot([center_x, center_x + 400 * np.cos(arad)],
                [center_y, center_y + 400 * np.sin(arad)],
                color='#0e3a6a', lw=0.5, ls='--', alpha=0.35, zorder=2)

    # 3D Dashboard Perspective Transform
    def proj_3d(u, v, z, yaw_deg):
        y_rad = np.radians(yaw_deg)
        x_rot = u * np.cos(y_rad) - z * np.sin(y_rad)
        z_rot = u * np.sin(y_rad) + z * np.cos(y_rad) + 700
        scale = 700 / z_rot
        return center_x + x_rot * scale, center_y + v * scale

    # Draw 3 Curved Holographic UI Panels (Left Wing, Center Visor, Right Terminal)
    panels_spec = [
        ("LEFT TELEMETRY WING", -280, 0, -32, '#00f5ff', '#051f3d'),
        ("CENTER QUANTUM CORE VISOR", 0, 0, 0, '#ffffff', '#082a54'),
        ("RIGHT CONVERSATIONAL FLIGHT DECK", 280, 0, 32, '#00f5ff', '#051f3d')
    ]

    pw, ph = 120, 240
    for p_name, u_pos, v_pos, p_yaw, edge_c, face_c in panels_spec:
        # 3D Quad in perspective
        q_pts = [
            proj_3d(u_pos - pw, v_pos - ph, 0, p_yaw),
            proj_3d(u_pos + pw, v_pos - ph, 0, p_yaw),
            proj_3d(u_pos + pw, v_pos + ph, 0, p_yaw),
            proj_3d(u_pos - pw, v_pos + ph, 0, p_yaw)
        ]
        q_x = [p[0] for p in q_pts]
        q_y = [p[1] for p in q_pts]
        ax.fill(q_x, q_y, color=face_c, alpha=0.65, zorder=4)
        ax.plot(q_x + [q_x[0]], q_y + [q_y[0]], color=edge_c, lw=1.6, zorder=5)

        # Internal Sub-Grid
        for du in np.linspace(-pw, pw, 5):
            pt1 = proj_3d(u_pos + du, v_pos - ph, 0, p_yaw)
            pt2 = proj_3d(u_pos + du, v_pos + ph, 0, p_yaw)
            ax.plot([pt1[0], pt2[0]], [pt1[1], pt2[1]], color=edge_c, lw=0.4, alpha=0.3, zorder=4)
        for dv in np.linspace(-ph, ph, 7):
            pt1 = proj_3d(u_pos - pw, v_pos + dv, 0, p_yaw)
            pt2 = proj_3d(u_pos + pw, v_pos + dv, 0, p_yaw)
            ax.plot([pt1[0], pt2[0]], [pt1[1], pt2[1]], color=edge_c, lw=0.4, alpha=0.3, zorder=4)

        # Panel Title
        title_pt = proj_3d(u_pos, v_pos - ph - 24, 0, p_yaw)
        ax.text(title_pt[0], title_pt[1], p_name, color=edge_c, fontsize=7.5,
                weight='bold', family='monospace', ha='center', va='center')

    # Draw Center Visor Holographic Core Ring & Vector Rays
    cv_center = proj_3d(0, 0, 0, 0)
    for cr in [45, 90, 135]:
        circ = plt.Circle(cv_center, cr, color='#00f5ff', fill=False, lw=1.2, ls='-', zorder=6)
        ax.add_patch(circ)
    for cra in range(0, 360, 45):
        crad = np.radians(cra)
        ax.plot([cv_center[0], cv_center[0] + 135 * np.cos(crad)],
                [cv_center[1], cv_center[1] + 135 * np.sin(crad)],
                color='#00f5ff', lw=0.8, ls='--', alpha=0.6, zorder=6)
    ax.scatter(*cv_center, color='#ffffff', s=55, zorder=7)
    ax.text(cv_center[0], cv_center[1] + 15, "QUANTUM EMITTER CORE (MAT-03)", color='#ffffff',
            fontsize=7, family='monospace', ha='center', weight='bold')

    # 4 Floating Material Test Coupons (Specimens MAT-01 to MAT-04)
    # Positioned in open quadrant space above and below the 3D console wings
    coupons = [
        ("MAT-01: FROSTED AEROGEL GLASS", center_x - 260, center_y - 330, '#38bdf8', 'IOR: 1.450 | T: 0.88'),
        ("MAT-02: BRUSHED TITANIUM FRAME", center_x + 260, center_y - 330, '#e2e8f0', 'METAL: 0.95 | R: 0.22'),
        ("MAT-03: ELECTROLUMINESCENT PHOSPHOR", center_x - 260, center_y + 340, '#00f5ff', 'LAMBDA: 485nm | 1200 cd/m²'),
        ("MAT-04: ANTI-REFLECTIVE FLUOROPOLYMER", center_x + 260, center_y + 340, '#a855f7', 'THICK: 120nm | T: 99.4%')
    ]

    for c_title, cx_pos, cy_pos, c_col, c_sub in coupons:
        # Circular test swatch with concentric caliper rings
        sw_circ = plt.Circle((cx_pos, cy_pos), 36, color=c_col, fill=True, alpha=0.15, zorder=5)
        ax.add_patch(sw_circ)
        sw_border = plt.Circle((cx_pos, cy_pos), 36, color=c_col, fill=False, lw=1.2, zorder=6)
        ax.add_patch(sw_border)
        sw_inner = plt.Circle((cx_pos, cy_pos), 22, color=c_col, fill=False, lw=0.6, ls='--', zorder=6)
        ax.add_patch(sw_inner)
        # Crosshair lines
        ax.plot([cx_pos - 45, cx_pos + 45], [cy_pos, cy_pos], color=c_col, lw=0.6, ls='-.', zorder=6)
        ax.plot([cx_pos, cx_pos], [cy_pos - 45, cy_pos + 45], color=c_col, lw=0.6, ls='-.', zorder=6)
        # Specimen Text
        ax.text(cx_pos, cy_pos - 52, c_title, color=c_col, fontsize=7.2, weight='bold',
                family='monospace', ha='center')
        ax.text(cx_pos, cy_pos + 52, c_sub, color='#94a3b8', fontsize=6.5,
                family='monospace', ha='center')
        # Connecting leader arrow to dashboard
        ax.annotate('', xy=cv_center, xytext=(cx_pos, cy_pos),
                    arrowprops=dict(arrowstyle='->', color=c_col, lw=0.9, ls=':'))

    # Centerpiece Title Banner
    ax.text(center_x, 50, "3D CINEMATIC UI DASHBOARD: MULTI-MATERIAL SPATIAL OPTICS SCHEMATIC",
            color='#00f5ff', fontsize=12, weight='bold', family='monospace', ha='center')
    ax.text(center_x, 70, "CURVED PANORAMIC COCKPIT CONSOLE | 7-MATERIAL INTEGRATION | PBR DIELECTRIC-CONDUCTOR MATRIX",
            color='#94a3b8', fontsize=8, family='monospace', ha='center')

    # =========================================================================
    # LEFT PANEL: MATERIAL REGISTER, FRESNEL CALCULUS, GGX DISTRIBUTION
    # =========================================================================
    lp_x = 36
    lp_w = 460

    # Box 1: Material Specification Register Table
    b1_y = 36
    b1_h = 240
    ax.add_patch(patches.Rectangle((lp_x, b1_y), lp_w, b1_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(lp_x + 14, b1_y + 20, "DASHBOARD MATERIAL SPECIFICATION REGISTER", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b1_y + 30, b1_y + 30], color='#00f5ff', lw=0.8)

    # Register Table Headers
    ax.text(lp_x + 10, b1_y + 44, "MAT ID", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.text(lp_x + 65, b1_y + 44, "MATERIAL NAME", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.text(lp_x + 205, b1_y + 44, "IOR (n)", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.text(lp_x + 258, b1_y + 44, "ROUGH", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.text(lp_x + 310, b1_y + 44, "TRANSMIT", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.text(lp_x + 372, b1_y + 44, "APPLICATION", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.plot([lp_x + 8, lp_x + lp_w - 8], [b1_y + 50, b1_y + 50], color='#0e3a6a', lw=0.6)

    mat_table = [
        ("MAT-01", "Frosted Aerogel Glass", "1.450", "0.08", "88.0%", "Flight Deck"),
        ("MAT-02", "Brushed Dark Titanium", "2.160", "0.22", "0.0%", "Chassis/Pillar"),
        ("MAT-03", "Cyan Phosphor Film", "1.620", "0.02", "94.5%", "HUD Glyphs"),
        ("MAT-04", "Fluoropolymer AR Topcoat", "1.340", "0.01", "99.4%", "AR Shield"),
        ("MAT-05", "Carbon Fiber Matrix", "1.780", "0.45", "0.0%", "Truss Armature"),
        ("MAT-06", "Liquid Crystal SLM", "1.520", "0.05", "82.0%", "Dyn Telemetry"),
        ("MAT-07", "Silica Waveguide Core", "1.460", "0.00", "99.8%", "Optical Bus")
    ]
    for mi, (mid, mname, mior, mrough, mtrans, mapp) in enumerate(mat_table):
        my = b1_y + 68 + mi * 23
        ax.text(lp_x + 10, my, mid, color='#00f5ff', fontsize=7.0, family='monospace', weight='bold')
        ax.text(lp_x + 65, my, mname, color='#ffffff', fontsize=6.8, family='monospace')
        ax.text(lp_x + 205, my, mior, color='#38bdf8', fontsize=6.8, family='monospace')
        ax.text(lp_x + 258, my, mrough, color='#e2e8f0', fontsize=6.8, family='monospace')
        ax.text(lp_x + 310, my, mtrans, color='#10b981', fontsize=6.8, family='monospace')
        ax.text(lp_x + 372, my, mapp, color='#a855f7', fontsize=6.8, family='monospace')

    # Box 2: Thin-Film Interference & Fresnel Reflection Calculus
    b2_y = 290
    b2_h = 240
    ax.add_patch(patches.Rectangle((lp_x, b2_y), lp_w, b2_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(lp_x + 14, b2_y + 20, "FRESNEL DIELECTRIC EQUATIONS & THIN-FILM AR", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b2_y + 30, b2_y + 30], color='#00f5ff', lw=0.8)

    # Fresnel Formula Text
    f_eqs = [
        r"r_s = [n1*cos(theta_i) - n2*cos(theta_t)] / [n1*cos(theta_i) + n2*cos(theta_t)]",
        r"r_p = [n2*cos(theta_i) - n1*cos(theta_t)] / [n2*cos(theta_i) + n1*cos(theta_t)]",
        r"R_Schlick(theta) = R_0 + (1 - R_0) * (1 - cos(theta))^5",
        r"Thin-Film Thickness: d = lambda / (4 * n_film) = 485nm / (4*1.34) = 90.5 nm"
    ]
    for fi, fl in enumerate(f_eqs):
        ax.text(lp_x + 14, b2_y + 50 + fi * 18, fl, color='#38bdf8', fontsize=7.0, family='monospace')

    # Fresnel Curve Plot
    theta_deg = np.linspace(0, 90, 100)
    theta_rad = np.radians(theta_deg)
    # Schlick approximation for Glass (R0 = 0.04) and Titanium (R0 = 0.65)
    r_glass = 0.04 + (1 - 0.04) * (1 - np.cos(theta_rad))**5
    r_metal = 0.65 + (1 - 0.65) * (1 - np.cos(theta_rad))**5

    plot_x0 = lp_x + 70
    plot_y0 = b2_y + 215
    plot_w = 340
    plot_h = 75

    ax.plot([plot_x0, plot_x0 + plot_w], [plot_y0, plot_y0], color='#0e3a6a', lw=0.8)
    ax.plot([plot_x0, plot_x0], [plot_y0, plot_y0 - plot_h], color='#0e3a6a', lw=0.8)

    curve_x = plot_x0 + (theta_deg / 90) * plot_w
    curve_y_g = plot_y0 - r_glass * plot_h
    curve_y_m = plot_y0 - r_metal * plot_h
    ax.plot(curve_x, curve_y_g, color='#00f5ff', lw=1.4, label='Glass (n=1.45)')
    ax.plot(curve_x, curve_y_m, color='#ec4899', lw=1.4, label='Titanium (n=2.16)')
    ax.text(plot_x0 + 10, plot_y0 - 15, "MAT-01 Aerogel Glass", color='#00f5ff', fontsize=6.8, family='monospace')
    ax.text(plot_x0 + 10, plot_y0 - 55, "MAT-02 Titanium Frame", color='#ec4899', fontsize=6.8, family='monospace')
    ax.text(plot_x0 + plot_w - 45, plot_y0 + 12, "90° (Glance)", color='#64748b', fontsize=6.5, family='monospace')
    ax.text(plot_x0, plot_y0 + 12, "0° (Normal)", color='#64748b', fontsize=6.5, family='monospace')

    # Box 3: Cook-Torrance Microfacet BRDF & GGX Normal Distribution
    b3_y = 544
    b3_h = 240
    ax.add_patch(patches.Rectangle((lp_x, b3_y), lp_w, b3_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(lp_x + 14, b3_y + 20, "COOK-TORRANCE MICROFACET BRDF & GGX DISTRIBUTION", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b3_y + 30, b3_y + 30], color='#00f5ff', lw=0.8)

    ax.text(lp_x + 14, b3_y + 48, r"f_r = [D(h) * F(v,h) * G(l,v,h)] / [4 * (n.l) * (n.v)]",
            color='#ffffff', fontsize=7.5, family='monospace', weight='bold')
    ax.text(lp_x + 14, b3_y + 68, r"D_GGX(m) = alpha^2 / [pi * ((n.m)^2 * (alpha^2 - 1) + 1)^2]",
            color='#38bdf8', fontsize=7.2, family='monospace')

    # GGX Bell Curves for alpha = 0.08, 0.22, 0.45
    ggx_x0 = lp_x + 70
    ggx_y0 = b3_y + 215
    ax.plot([ggx_x0, ggx_x0 + plot_w], [ggx_y0, ggx_y0], color='#0e3a6a', lw=0.8)
    ax.plot([ggx_x0 + plot_w/2, ggx_x0 + plot_w/2], [ggx_y0, ggx_y0 - plot_h], color='#0e3a6a', lw=0.8, ls=':')

    phi = np.linspace(-np.pi/2, np.pi/2, 120)
    for alpha, col, lbl in [(0.08, '#00f5ff', 'alpha = 0.08 (Smooth Glass)'),
                            (0.22, '#a855f7', 'alpha = 0.22 (Brushed Metal)'),
                            (0.45, '#38bdf8', 'alpha = 0.45 (Rough Composite)')]:
        d_val = (alpha**2) / (np.pi * (np.cos(phi)**2 * (alpha**2 - 1) + 1)**2)
        d_norm = d_val / np.max(d_val)
        curve_gx = ggx_x0 + (phi + np.pi/2) / np.pi * plot_w
        curve_gy = ggx_y0 - d_norm * (plot_h - 10)
        ax.plot(curve_gx, curve_gy, color=col, lw=1.3)
    ax.text(lp_x + 14, b3_y + 230, "Specular Lobe Profile: High Peak Specular vs Diffuse Tail",
            color='#94a3b8', fontsize=7.0, family='monospace')

    # Box 4: Spectral Optical Transmittance & Absorption Curves
    b4_y = 798
    b4_h = 246
    ax.add_patch(patches.Rectangle((lp_x, b4_y), lp_w, b4_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(lp_x + 14, b4_y + 20, "SPECTRAL TRANSMITTANCE & WAVELENGTH ABSORPTION", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b4_y + 30, b4_y + 30], color='#00f5ff', lw=0.8)

    # Spectral Wave plot (380nm to 750nm)
    sp_x0 = lp_x + 60
    sp_y0 = b4_y + 160
    ax.plot([sp_x0, sp_x0 + 360], [sp_y0, sp_y0], color='#00f5ff', lw=1.0)
    ax.plot([sp_x0, sp_x0], [sp_y0, sp_y0 - 100], color='#00f5ff', lw=1.0)

    wl = np.linspace(380, 750, 100)
    # Peak at 485nm (Cyan Phosphor Emission Peak)
    trans_curve = 0.15 + 0.82 * np.exp(-((wl - 485) / 45)**2) + 0.10 * np.exp(-((wl - 550) / 120)**2)
    trans_x = sp_x0 + (wl - 380) / (750 - 380) * 360
    trans_y = sp_y0 - trans_curve * 95
    ax.plot(trans_x, trans_y, color='#00f5ff', lw=1.8)
    ax.fill_between(trans_x, sp_y0, trans_y, color='#00f5ff', alpha=0.18)

    ax.scatter(sp_x0 + (485 - 380)/(750 - 380)*360, sp_y0 - 0.97*95, color='#ffffff', s=35, zorder=6)
    ax.text(sp_x0 + (485 - 380)/(750 - 380)*360, sp_y0 - 0.97*95 - 12, "PEAK: 485nm (CYAN)",
            color='#ffffff', fontsize=7.0, weight='bold', family='monospace', ha='center')

    ax.text(sp_x0, sp_y0 + 15, "380nm (UV)", color='#64748b', fontsize=6.5, family='monospace')
    ax.text(sp_x0 + 180, sp_y0 + 15, "550nm (GREEN)", color='#64748b', fontsize=6.5, family='monospace')
    ax.text(sp_x0 + 320, sp_y0 + 15, "750nm (IR)", color='#64748b', fontsize=6.5, family='monospace')

    ax.text(lp_x + 14, b4_y + 195, "QUANTUM EFFICIENCY: eta = 0.945 @ 485 nm EMISSION BAND",
            color='#ffffff', fontsize=7.2, family='monospace')
    ax.text(lp_x + 14, b4_y + 215, "OPTICAL ATTENUATION: alpha < 0.002 dB/mm THROUGH AEROGEL CORE",
            color='#94a3b8', fontsize=7.0, family='monospace')

    # =========================================================================
    # RIGHT PANEL: MICROSCOPIC STRATIFICATION, SNELL'S LAW & CAD TITLE BLOCK
    # =========================================================================
    rp_x = 1424
    rp_w = 460

    # Box 1: Microscopic Material Cross-Section (Layer Stratification)
    p1_y = 36
    p1_h = 240
    ax.add_patch(patches.Rectangle((rp_x, p1_y), rp_w, p1_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(rp_x + 14, p1_y + 20, "MICROSCOPIC MATERIAL CROSS-SECTION (5 LAYERS)", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([rp_x, rp_x + rp_w], [p1_y + 30, p1_y + 30], color='#00f5ff', lw=0.8)

    # 5 Stratified Horizontal Layers
    strat_layers = [
        ("LAYER 1: FLUOROPOLYMER AR COAT", "120 nm", 12, '#38bdf8', '//'),
        ("LAYER 2: CYAN PHOSPHOR HUD EMITTER", "25 um", 22, '#00f5ff', '\\\\'),
        ("LAYER 3: FROSTED AEROGEL GLASS CORE", "4.0 mm", 65, '#0a3264', ''),
        ("LAYER 4: LIQUID CRYSTAL SLM SHUTTER", "15 um", 20, '#a855f7', 'xx'),
        ("LAYER 5: TITANIUM STRUCTURAL BACKPLANE", "2.5 mm", 45, '#051f3d', '//')
    ]
    cur_ly = p1_y + 45
    for lname, lthick, lh, lcol, lhatch in strat_layers:
        rect = patches.Rectangle((rp_x + 20, cur_ly), 260, lh, edgecolor=lcol,
                                 facecolor=lcol if lhatch=='' else '#04152d',
                                 hatch=lhatch, lw=1.0, alpha=0.85)
        ax.add_patch(rect)
        ax.text(rp_x + 290, cur_ly + lh/2, f"{lname} [{lthick}]", color='#e2e8f0',
                fontsize=6.8, family='monospace', va='center')
        cur_ly += lh + 4

    dim_line(rp_x + 14, p1_y + 45, rp_x + 14, cur_ly - 4, 'TOTAL: 6.54 mm', offset=6, is_vert=True)

    # Box 2: Optical Ray-Tracing & Snell's Law Refraction Schematic
    p2_y = 290
    p2_h = 240
    ax.add_patch(patches.Rectangle((rp_x, p2_y), rp_w, p2_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(rp_x + 14, p2_y + 20, "OPTICAL RAY-TRACING & INTERNAL SCATTERING", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([rp_x, rp_x + rp_w], [p2_y + 30, p2_y + 30], color='#00f5ff', lw=0.8)

    # Interface Surface Line
    int_y = p2_y + 115
    ax.plot([rp_x + 30, rp_x + rp_w - 30], [int_y, int_y], color='#00f5ff', lw=1.6)
    # Normal Line
    norm_x = rp_x + 190
    ax.plot([norm_x, norm_x], [int_y - 75, int_y + 90], color='#38bdf8', lw=0.8, ls='-.')
    ax.text(norm_x - 6, int_y - 68, "NORMAL", color='#38bdf8', fontsize=6.5, family='monospace', ha='right')

    # Incident Ray (45 degrees)
    ax.annotate('', xy=(norm_x, int_y), xytext=(norm_x - 70, int_y - 70),
                arrowprops=dict(arrowstyle='->', color='#ffffff', lw=1.5))
    ax.text(norm_x - 80, int_y - 45, "INCIDENT RAY\n(theta_i = 45°)", color='#ffffff',
            fontsize=6.5, family='monospace', ha='right')

    # Specular Reflected Ray (45 degrees)
    ax.annotate('', xy=(norm_x + 70, int_y - 70), xytext=(norm_x, int_y),
                arrowprops=dict(arrowstyle='->', color='#00f5ff', lw=1.5))
    ax.text(norm_x + 75, int_y - 45, "SPECULAR REFLECTION\n(theta_r = 45°)", color='#00f5ff',
            fontsize=6.5, family='monospace')

    # Refracted Ray (Snell: sin(theta_t) = sin(45)/1.45 = 0.487 -> theta_t = 29.2 deg)
    refr_x = norm_x + 45
    refr_y = int_y + 80
    ax.annotate('', xy=(refr_x, refr_y), xytext=(norm_x, int_y),
                arrowprops=dict(arrowstyle='->', color='#38bdf8', lw=1.5))
    ax.text(refr_x + 10, refr_y, "REFRACTED RAY\n(theta_t = 29.2°)", color='#38bdf8',
            fontsize=6.5, family='monospace')

    # Subsurface Scattering Diffusion Rays inside medium
    for s_ang in [60, 110, 150]:
        s_rad = np.radians(s_ang)
        sx = norm_x + 40 * np.cos(s_rad)
        sy = int_y + 40 * np.sin(s_rad)
        ax.plot([norm_x, sx], [int_y, sy], color='#a855f7', lw=1.0, ls=':')
    ax.text(norm_x - 110, int_y + 55, "SUBSURFACE SCATTERING\n(AEROGEL MATRIX)", color='#a855f7',
            fontsize=6.5, family='monospace')

    # Box 3: Thermal Dissipation & Environmental Envelope
    p3_y = 544
    p3_h = 240
    ax.add_patch(patches.Rectangle((rp_x, p3_y), rp_w, p3_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(rp_x + 14, p3_y + 20, "THERMAL & MECHANICAL PERFORMANCE ENVELOPE", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([rp_x, rp_x + rp_w], [p3_y + 30, p3_y + 30], color='#00f5ff', lw=0.8)

    specs_env = [
        ("THERMAL CONDUCTIVITY (k):", "21.9 W/(m·K) [Titanium Backplane]"),
        ("COEFFICIENT OF THERMAL EXPANSION:", "alpha = 8.6 x 10^-6 /K"),
        ("OPERATING TEMPERATURE RANGE:", "-20°C to +85°C (Stable Optics)"),
        ("VIBRATION DAMPING RATIO:", "zeta = 0.88 (Resonant Freq = 14.5 Hz)"),
        ("DIELECTRIC BREAKDOWN VOLTAGE:", "18.5 kV/mm (Aerogel Core)"),
        ("SURFACE SCRATCH RESISTANCE:", "9H Pencil Hardness (Fluoropolymer)")
    ]
    for ei, (ek, ev) in enumerate(specs_env):
        ey = p3_y + 55 + ei * 24
        ax.text(rp_x + 14, ey, ek, color='#00f5ff', fontsize=7.0, weight='bold', family='monospace')
        ax.text(rp_x + 14, ey + 12, ev, color='#e2e8f0', fontsize=6.8, family='monospace')

    # =========================================================================
    # MASTER ENGINEERING CAD TITLE BLOCK (BOTTOM-RIGHT)
    # =========================================================================
    tb_y = 798
    tb_h = 246
    ax.add_patch(patches.Rectangle((rp_x, tb_y), rp_w, tb_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.8))
    # Horizontal divider lines
    ax.plot([rp_x, rp_x + rp_w], [tb_y + 35, tb_y + 35], color='#00f5ff', lw=1.2)
    ax.plot([rp_x, rp_x + rp_w], [tb_y + 105, tb_y + 105], color='#00f5ff', lw=1.2)
    ax.plot([rp_x, rp_x + rp_w], [tb_y + 160, tb_y + 160], color='#00f5ff', lw=1.2)
    # Vertical divider line
    ax.plot([rp_x + 270, rp_x + 270], [tb_y + 105, tb_y + tb_h], color='#00f5ff', lw=1.2)

    # Title Block Header
    ax.text(rp_x + rp_w/2, tb_y + 22, "COGNEVANCE TECHNOLOGIES - AI & MACHINE LEARNING",
            color='#94a3b8', fontsize=8.5, weight='bold', family='monospace', ha='center')

    # Blueprint Main Title
    ax.text(rp_x + 14, tb_y + 55, "MASTER ARCHITECTURAL CAD BLUEPRINT", color='#00f5ff',
            fontsize=10.5, weight='bold', family='monospace')
    ax.text(rp_x + 14, tb_y + 75, "3D CINEMATIC UI DASHBOARD: MATERIAL ARCHITECTURE",
            color='#ffffff', fontsize=8.5, weight='bold', family='monospace')
    ax.text(rp_x + 14, tb_y + 94, "7-MATERIAL OPTICAL PIPELINE & PBR SPECIFICATION V4.0",
            color='#38bdf8', fontsize=7.2, family='monospace')

    # Candidate & Role
    ax.text(rp_x + 14, tb_y + 124, "CANDIDATE: ANIKET", color='#ffffff', fontsize=8.5,
            family='monospace', weight='bold')
    ax.text(rp_x + 14, tb_y + 142, "ROLE: LEVEL 2 AI CHATBOT LEAD", color='#94a3b8',
            fontsize=7.2, family='monospace')

    # QA & Reviewer
    ax.text(rp_x + 282, tb_y + 124, "QA: MR. PANDA", color='#ffffff', fontsize=8.5,
            family='monospace', weight='bold')
    ax.text(rp_x + 282, tb_y + 142, "STATUS: ARCHITECTURALLY VERIFIED", color='#10b981',
            fontsize=7.0, family='monospace', weight='bold')

    # ANSI 3rd Angle Projection Symbol
    sym_x, sym_y = rp_x + 36, tb_y + 195
    ax.plot([sym_x - 16, sym_x + 8], [sym_y - 10, sym_y - 5], color='#00f5ff', lw=1.0)
    ax.plot([sym_x - 16, sym_x + 8], [sym_y + 10, sym_y + 5], color='#00f5ff', lw=1.0)
    ax.plot([sym_x - 16, sym_x - 16], [sym_y - 10, sym_y + 10], color='#00f5ff', lw=1.0)
    ax.plot([sym_x + 8, sym_x + 8], [sym_y - 5, sym_y + 5], color='#00f5ff', lw=1.0)
    c1 = plt.Circle((sym_x + 28, sym_y), 5, color='#00f5ff', fill=False, lw=1.0)
    c2 = plt.Circle((sym_x + 28, sym_y), 10, color='#00f5ff', fill=False, lw=1.0)
    ax.add_patch(c1)
    ax.add_patch(c2)
    ax.plot([sym_x - 22, sym_x + 44], [sym_y, sym_y], color='#38bdf8', lw=0.6, ls='-.')

    # Drawing Numbers & Sheet Info
    ax.text(rp_x + 90, tb_y + 185, "DWG: BP-UI-MAT-V4.0", color='#00f5ff',
            fontsize=7.8, family='monospace', weight='bold')
    ax.text(rp_x + 90, tb_y + 205, "SCALE: 1:1 METRIC | SHT: 01/01", color='#94a3b8',
            fontsize=7.0, family='monospace')
    ax.text(rp_x + 90, tb_y + 225, "RES: 3840x2160 (4K CAD DENSITY)", color='#38bdf8',
            fontsize=6.8, family='monospace')

    ax.text(rp_x + 282, tb_y + 185, "REV: F1 (MATERIAL MASTER)", color='#00f5ff',
            fontsize=7.8, family='monospace', weight='bold')
    ax.text(rp_x + 282, tb_y + 205, "DATE: 2026-11-30", color='#94a3b8',
            fontsize=7.0, family='monospace')
    ax.text(rp_x + 282, tb_y + 225, "ENV: THREE.JS PBR SHADER ENGINE", color='#e2e8f0',
            fontsize=6.8, family='monospace')

    # Save blueprint
    plt.tight_layout(pad=0)
    artifact_path = r"C:\Users\as712\.gemini\antigravity\brain\947f355e-0e8c-4e72-b919-511478da5766\master_ui_dashboard_material_cad_blueprint_v4.png"
    scratch_path = r"C:\Users\as712\.gemini\antigravity\scratch\cognevance_AIChatbot\static\renders\master_ui_dashboard_material_cad_blueprint_v4.png"
    os.makedirs(os.path.dirname(scratch_path), exist_ok=True)

    plt.savefig(artifact_path, facecolor='#030c1d', edgecolor='none', dpi=200)
    plt.savefig(scratch_path, facecolor='#030c1d', edgecolor='none', dpi=200)
    plt.close()
    print("SUCCESS: Master 3D UI Dashboard Material CAD Blueprint Generated Successfully!")

if __name__ == "__main__":
    create_ui_material_cad_blueprint()
