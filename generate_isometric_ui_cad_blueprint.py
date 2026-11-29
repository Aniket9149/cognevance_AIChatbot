"""
Master CAD Architectural Blueprint Generator: 3D Cinematic UI Skeleton & Structural Pillars
Candidate: Aniket | QA & Architecture: Mr. Panda | Cognevance Technologies
Generates an ultra-dense, authentic 3D isometric CAD engineering blueprint.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os

def create_master_ui_cad_blueprint():
    # 16:9 4K High Resolution Canvas (19.2 x 10.8 inches @ 200 DPI = 3840 x 2160)
    fig, ax = plt.subplots(figsize=(19.2, 10.8), dpi=200)
    fig.patch.set_facecolor('#041126')
    ax.set_facecolor('#041126')
    ax.set_xlim(0, 1920)
    ax.set_ylim(1080, 0) # Inverted Y for CAD blueprint orientation
    ax.axis('off')

    # 1. Fine Engineering Blueprint Grid (Major and Minor)
    for x in range(0, 1921, 20):
        lw = 0.5 if x % 100 == 0 else 0.18
        alpha = 0.35 if x % 100 == 0 else 0.15
        color = '#00f5ff' if x % 100 == 0 else '#0e3a6a'
        ax.plot([x, x], [0, 1080], color=color, linewidth=lw, alpha=alpha, zorder=1)
    for y in range(0, 1081, 20):
        lw = 0.5 if y % 100 == 0 else 0.18
        alpha = 0.35 if y % 100 == 0 else 0.15
        color = '#00f5ff' if y % 100 == 0 else '#0e3a6a'
        ax.plot([0, 1920], [y, y], color=color, linewidth=lw, alpha=alpha, zorder=1)

    # 2. Outer Technical Border Frame with Millimeter Ticks & Coordinate Zones
    border_margin = 16
    ax.plot([border_margin, 1920 - border_margin, 1920 - border_margin, border_margin, border_margin],
            [border_margin, border_margin, 1080 - border_margin, 1080 - border_margin, border_margin],
            color='#00f5ff', linewidth=1.8, zorder=2)
    inner_margin = 24
    ax.plot([inner_margin, 1920 - inner_margin, 1920 - inner_margin, inner_margin, inner_margin],
            [inner_margin, inner_margin, 1080 - inner_margin, 1080 - inner_margin, inner_margin],
            color='#00f5ff', linewidth=0.8, alpha=0.7, zorder=2)

    # Ruler ticks between border_margin and inner_margin
    for x in range(border_margin, 1920 - border_margin + 1, 10):
        h = 5 if x % 50 == 0 else (3 if x % 20 == 0 else 1.5)
        ax.plot([x, x], [border_margin, border_margin + h], color='#00f5ff', linewidth=0.5, alpha=0.8)
        ax.plot([x, x], [1080 - border_margin, 1080 - border_margin - h], color='#00f5ff', linewidth=0.5, alpha=0.8)
    for y in range(border_margin, 1080 - border_margin + 1, 10):
        w = 5 if y % 50 == 0 else (3 if y % 20 == 0 else 1.5)
        ax.plot([border_margin, border_margin + w], [y, y], color='#00f5ff', linewidth=0.5, alpha=0.8)
        ax.plot([1920 - border_margin, 1920 - border_margin - w], [y, y], color='#00f5ff', linewidth=0.5, alpha=0.8)

    # Coordinate Zones (A-K Top/Bottom, 1-10 Left/Right)
    cols = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K']
    step_x = (1920 - 2 * border_margin) / len(cols)
    for i, c in enumerate(cols):
        cx = border_margin + (i + 0.5) * step_x
        ax.text(cx, 11, c, color='#00f5ff', fontsize=7, family='monospace', ha='center', va='center')
        ax.text(cx, 1069, c, color='#00f5ff', fontsize=7, family='monospace', ha='center', va='center')
    rows = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
    step_y = (1080 - 2 * border_margin) / len(rows)
    for j, r in enumerate(rows):
        cy = border_margin + (j + 0.5) * step_y
        ax.text(10, cy, r, color='#00f5ff', fontsize=7, family='monospace', ha='center', va='center')
        ax.text(1910, cy, r, color='#00f5ff', fontsize=7, family='monospace', ha='center', va='center')

    # Helper function for dimension arrows
    def cad_dim(x1, y1, x2, y2, text, offset=12, is_vert=False, color='#38bdf8', fontsize=7.5):
        if is_vert:
            ax.annotate('', xy=(x1, y1), xytext=(x1, y2),
                        arrowprops=dict(arrowstyle='<->', color=color, lw=0.8))
            ax.text(x1 - offset, (y1 + y2) / 2, text, color=color, fontsize=fontsize,
                    family='monospace', rotation=90, ha='center', va='center')
        else:
            ax.annotate('', xy=(x1, y1), xytext=(x2, y1),
                        arrowprops=dict(arrowstyle='<->', color=color, lw=0.8))
            ax.text((x1 + x2) / 2, y1 - offset, text, color=color, fontsize=fontsize,
                    family='monospace', ha='center', va='center')

    # =========================================================================
    # CENTERPIECE: 3D ISOMETRIC ARCHITECTURAL SKELETON & EXPLODED UI PLATES
    # Isometric Transform: X_iso = (x - y)*cos(30), Y_iso = (x + y)*sin(30) - z
    # Center origin at (880, 560)
    # =========================================================================
    ox, oy = 880, 560
    cos30 = np.cos(np.radians(30))
    sin30 = np.sin(np.radians(30))

    def iso(x, y, z):
        return ox + (x - y) * cos30, oy + (x + y) * sin30 - z

    # 3D Coordinate Axis Marker
    ax_len = 70
    ax.annotate('', xy=iso(ax_len, 0, 0), xytext=iso(0, 0, 0),
                arrowprops=dict(arrowstyle='->', color='#00f5ff', lw=1.5))
    ax.text(*iso(ax_len + 15, 0, 0), "+X (WIDTH)", color='#00f5ff', fontsize=7, family='monospace')
    ax.annotate('', xy=iso(0, ax_len, 0), xytext=iso(0, 0, 0),
                arrowprops=dict(arrowstyle='->', color='#38bdf8', lw=1.5))
    ax.text(*iso(0, ax_len + 15, 0), "+Y (DEPTH)", color='#38bdf8', fontsize=7, family='monospace')
    ax.annotate('', xy=iso(0, 0, ax_len), xytext=iso(0, 0, 0),
                arrowprops=dict(arrowstyle='->', color='#a855f7', lw=1.5))
    ax.text(*iso(0, 0, ax_len + 15), "+Z (ELEVATION)", color='#a855f7', fontsize=7, family='monospace')

    # 1. Four 3D Load-Bearing Pillars / Columns (खंभे)
    # Base footprint: W = 640mm (-320 to +320), D = 380mm (-190 to +190), Height H = 340mm (Z: -120 to +220)
    col_corners = [(-320, -190), (320, -190), (320, 190), (-320, 190)]
    col_w = 24 # 24mm wide I-beam column profile
    for ci, (cx, cy) in enumerate(col_corners):
        # Draw 3D column as an extruded square column with cross braces
        p_b1 = iso(cx - col_w/2, cy - col_w/2, -120)
        p_b2 = iso(cx + col_w/2, cy - col_w/2, -120)
        p_b3 = iso(cx + col_w/2, cy + col_w/2, -120)
        p_b4 = iso(cx - col_w/2, cy + col_w/2, -120)

        p_t1 = iso(cx - col_w/2, cy - col_w/2, 220)
        p_t2 = iso(cx + col_w/2, cy - col_w/2, 220)
        p_t3 = iso(cx + col_w/2, cy + col_w/2, 220)
        p_t4 = iso(cx - col_w/2, cy + col_w/2, 220)

        # Base Footing Flange Plate
        b_flange = [iso(cx - col_w, cy - col_w, -120), iso(cx + col_w, cy - col_w, -120),
                    iso(cx + col_w, cy + col_w, -120), iso(cx - col_w, cy + col_w, -120)]
        ax.fill([p[0] for p in b_flange], [p[1] for p in b_flange], color='#062042', alpha=0.8, zorder=3)
        ax.plot([p[0] for p in b_flange] + [b_flange[0][0]], [p[1] for p in b_flange] + [b_flange[0][1]],
                color='#00f5ff', lw=1.2, zorder=3)

        # Column vertical struts
        for (pb, pt) in [(p_b1, p_t1), (p_b2, p_t2), (p_b3, p_t3), (p_b4, p_t4)]:
            ax.plot([pb[0], pt[0]], [pb[1], pt[1]], color='#00f5ff', lw=1.2, zorder=4)

        # Top Capital / Bracket Plate
        t_cap = [p_t1, p_t2, p_t3, p_t4]
        ax.fill([p[0] for p in t_cap], [p[1] for p in t_cap], color='#0a3264', alpha=0.9, zorder=5)
        ax.plot([p[0] for p in t_cap] + [p_t1[0]], [p[1] for p in t_cap] + [p_t1[1]], color='#00f5ff', lw=1.2, zorder=5)

        # Diagonal K-Truss bracing between adjacent columns
        if ci < 3:
            ncx, ncy = col_corners[ci+1]
            p_nb = iso(ncx, ncy, -120)
            p_nt = iso(ncx, ncy, 220)
            p_mid = iso((cx + ncx)/2, (cy + ncy)/2, 50)
            # Diagonal braces
            ax.plot([pb[0], p_mid[0]], [pb[1], p_mid[1]], color='#00f5ff', lw=0.6, ls='--', alpha=0.5, zorder=3)
            ax.plot([pt[0], p_mid[0]], [pt[1], p_mid[1]], color='#00f5ff', lw=0.6, ls='--', alpha=0.5, zorder=3)
            ax.plot([p_nb[0], p_mid[0]], [p_nb[1], p_mid[1]], color='#00f5ff', lw=0.6, ls='--', alpha=0.5, zorder=3)
            ax.plot([p_nt[0], p_mid[0]], [p_nt[1], p_mid[1]], color='#00f5ff', lw=0.6, ls='--', alpha=0.5, zorder=3)

    # Pillar Callout Labels
    p_col_call = iso(-320, -190, 100)
    ax.annotate('STRUCTURAL PILLAR COL-01 (HEAVY LOAD-BEARING I-BEAM)', xy=p_col_call,
                xytext=(p_col_call[0] - 180, p_col_call[1] - 80),
                arrowprops=dict(facecolor='#00f5ff', edgecolor='#00f5ff', arrowstyle='->', lw=1.0),
                color='#00f5ff', fontsize=7.5, family='monospace', weight='bold')

    # Top Perimeter Perimeter Tie Beams (Ring Header)
    ring_top = [iso(cx, cy, 220) for (cx, cy) in col_corners]
    ax.plot([p[0] for p in ring_top] + [ring_top[0][0]], [p[1] for p in ring_top] + [ring_top[0][1]],
            color='#00f5ff', lw=1.8, zorder=5)
    # Bottom Perimeter Tie Beams (Foundation Ring)
    ring_bot = [iso(cx, cy, -120) for (cx, cy) in col_corners]
    ax.plot([p[0] for p in ring_bot] + [ring_bot[0][0]], [p[1] for p in ring_bot] + [ring_bot[0][1]],
            color='#00f5ff', lw=1.4, ls=':', alpha=0.7, zorder=3)

    # 2. Camera Viewport Frustum Pyramid (Radiating from Camera Apex)
    cam_x, cam_y, cam_z = 0, -400, 230 # Camera eye point
    p_cam = iso(cam_x, cam_y, cam_z)
    ax.scatter(*p_cam, color='#ffffff', s=45, zorder=10)
    ax.text(p_cam[0], p_cam[1] - 14, "CAMERA APEX (FOV: 60° HORIZ, 45° VERT)", color='#ffffff',
            fontsize=7.5, weight='bold', family='monospace', ha='center')

    # Frustum Base Corners on Base Viewport Plane (Z: -60)
    frustum_base = [iso(-380, -150, -60), iso(380, -150, -60), iso(380, 220, -60), iso(-380, 220, -60)]
    for fb in frustum_base:
        ax.plot([p_cam[0], fb[0]], [p_cam[1], fb[1]], color='#38bdf8', lw=0.8, ls='-.', alpha=0.6, zorder=4)
    ax.plot([p[0] for p in frustum_base] + [frustum_base[0][0]], [p[1] for p in frustum_base] + [frustum_base[0][1]],
            color='#38bdf8', lw=1.2, ls='-.', alpha=0.7, zorder=4)
    ax.text(frustum_base[1][0] + 15, frustum_base[1][1], "1920x1080 VIEWPORT FRUSTUM BASE",
            color='#38bdf8', fontsize=7, family='monospace')

    # 3. Stacked Exploded Isometric Holographic UI Plates
    layers = [
        ("Z: 0 BASE VIEWPORT SUBSTRATE", -90, '#062046', '#00f5ff', 0.4),
        ("Z: 1 3D CORE SPATIAL ARENA", -20, '#0a2e5c', '#38bdf8', 0.5),
        ("Z: 10 CAD TELEMETRY HUD OVERLAY", 60, '#0e3a6a', '#00f5ff', 0.6),
        ("Z: 13 TOP COMMAND DECK TRUSS", 130, '#10447a', '#a855f7', 0.7),
        ("Z: 20 FLIGHT DECK TERMINAL", 200, '#14508c', '#00f5ff', 0.85)
    ]

    pw, pd = 350, 200 # Plane half-width, half-depth
    for l_title, lz, face_c, edge_c, alph in layers:
        pts = [iso(-pw, -pd, lz), iso(pw, -pd, lz), iso(pw, pd, lz), iso(-pw, pd, lz)]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        # Translucent plane fill
        ax.fill(xs, ys, color=face_c, alpha=0.35, zorder=6)
        ax.plot(xs + [xs[0]], ys + [ys[0]], color=edge_c, lw=1.2, alpha=alph, zorder=6)

        # Subtle sub-grid on each isometric plane
        for sub_u in np.linspace(-pw, pw, 7):
            p1 = iso(sub_u, -pd, lz)
            p2 = iso(sub_u, pd, lz)
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=edge_c, lw=0.35, alpha=0.25, zorder=6)
        for sub_v in np.linspace(-pd, pd, 5):
            p1 = iso(-pw, sub_v, lz)
            p2 = iso(pw, sub_v, lz)
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=edge_c, lw=0.35, alpha=0.25, zorder=6)

        # Plate corner alignment ticks
        for p in pts:
            ax.scatter(p[0], p[1], color=edge_c, s=12, zorder=7)

        # Layer Label with leader line
        lbl_pt = iso(pw + 20, 0, lz)
        ax.plot([pts[1][0], lbl_pt[0]], [pts[1][1], lbl_pt[1]], color=edge_c, lw=0.8, ls=':')
        ax.text(lbl_pt[0] + 8, lbl_pt[1], l_title, color=edge_c, fontsize=7.2, weight='bold',
                family='monospace', va='center')

    # Detailed Features inside specific isometric plates:
    # On Z: 1 (Core Arena): Draw 3D Gimbal Orbit Rings
    z_core = -20
    theta = np.linspace(0, 2*np.pi, 64)
    r_orbit = 110
    ring_x = r_orbit * np.cos(theta)
    ring_y = r_orbit * np.sin(theta)
    ring_pts = [iso(rx, ry, z_core) for rx, ry in zip(ring_x, ring_y)]
    ax.plot([p[0] for p in ring_pts], [p[1] for p in ring_pts], color='#00f5ff', lw=1.4, zorder=8)
    # Tilted gimbal ring
    ring_pts2 = [iso(rx, ry * np.cos(np.radians(45)), z_core + ry * np.sin(np.radians(45))) for rx, ry in zip(ring_x, ring_y)]
    ax.plot([p[0] for p in ring_pts2], [p[1] for p in ring_pts2], color='#a855f7', lw=1.2, ls='--', zorder=8)
    # Center core sphere node
    p_center = iso(0, 0, z_core)
    ax.scatter(*p_center, color='#ffffff', s=60, zorder=9)
    ax.text(p_center[0] + 15, p_center[1], "QUANTUM CORE NODE (R=420mm RAY TARGET)", color='#ffffff',
            fontsize=7, family='monospace', weight='bold')

    # On Z: 20: Floating Right-Wing Flight Deck Terminal
    z_term = 200
    tw_min, tw_max = 140, 330
    td_min, td_max = -180, 180
    term_pts = [iso(tw_min, td_min, z_term), iso(tw_max, td_min, z_term),
                iso(tw_max, td_max, z_term), iso(tw_min, td_max, z_term)]
    ax.fill([p[0] for p in term_pts], [p[1] for p in term_pts], color='#0a3264', alpha=0.75, zorder=9)
    ax.plot([p[0] for p in term_pts] + [term_pts[0][0]], [p[1] for p in term_pts] + [term_pts[0][1]],
            color='#00f5ff', lw=2.0, zorder=9)
    # Cantilever Mounting Bracket connecting flight deck to right column
    bracket_col = iso(320, 0, z_term)
    bracket_term = iso(tw_min, 0, z_term)
    ax.plot([bracket_col[0], bracket_term[0]], [bracket_col[1], bracket_term[1]], color='#00f5ff', lw=2.5, zorder=9)
    ax.text((bracket_col[0] + bracket_term[0])/2, (bracket_col[1] + bracket_term[1])/2 - 10,
            "CANTILEVER MOUNT", color='#38bdf8', fontsize=6.5, family='monospace', ha='center')

    # Optical Waveguide Bus Lines (left channel dropping through layers)
    bus_x = -340
    for by in [-100, -50, 0, 50, 100]:
        top_b = iso(bus_x, by, 220)
        bot_b = iso(bus_x, by, -120)
        ax.plot([top_b[0], bot_b[0]], [top_b[1], bot_b[1]], color='#00f5ff', lw=0.9, ls='-.', alpha=0.6)
    ax.text(iso(bus_x - 30, 0, 50)[0], iso(bus_x - 30, 0, 50)[1],
            "OPTICAL SIGNAL FLOW BUS (Z-PLANE BUS)", color='#00f5ff', fontsize=7,
            rotation=60, family='monospace', ha='center')

    # Centerpiece Header Banner
    ax.text(880, 48, "MASTER 3D ISOMETRIC ARCHITECTURAL SKELETON & LOAD-BEARING PILLARS",
            color='#00f5ff', fontsize=12, weight='bold', family='monospace', ha='center')
    ax.text(880, 68, "EXPLODED Z-PLANE STACKING HIERARCHY | CANTILEVER TRUSS BRACKETS | METRIC CALIPER ENVELOPE",
            color='#94a3b8', fontsize=8, family='monospace', ha='center')

    # =========================================================================
    # LEFT PANEL: TECHNICAL REGISTERS, PROJECTION MATRICES & FFT SPECTROGRAM
    # =========================================================================
    lp_x = 36
    lp_w = 460

    # Box 1: Structural Pillar Specification Register Table
    b1_y = 36
    b1_h = 240
    ax.add_patch(patches.Rectangle((lp_x, b1_y), lp_w, b1_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(lp_x + 14, b1_y + 20, "STRUCTURAL PILLAR SPECIFICATION REGISTER", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b1_y + 30, b1_y + 30], color='#00f5ff', lw=0.8)

    # Register Table Headers
    ax.text(lp_x + 14, b1_y + 45, "PILLAR ID", color='#94a3b8', fontsize=7, weight='bold', family='monospace')
    ax.text(lp_x + 90, b1_y + 45, "SECTION", color='#94a3b8', fontsize=7, weight='bold', family='monospace')
    ax.text(lp_x + 175, b1_y + 45, "HEIGHT", color='#94a3b8', fontsize=7, weight='bold', family='monospace')
    ax.text(lp_x + 245, b1_y + 45, "YIELD (kN)", color='#94a3b8', fontsize=7, weight='bold', family='monospace')
    ax.text(lp_x + 335, b1_y + 45, "DAMPING", color='#94a3b8', fontsize=7, weight='bold', family='monospace')
    ax.text(lp_x + 405, b1_y + 45, "STATUS", color='#94a3b8', fontsize=7, weight='bold', family='monospace')
    ax.plot([lp_x + 8, lp_x + lp_w - 8], [b1_y + 52, b1_y + 52], color='#0e3a6a', lw=0.6)

    pillar_data = [
        ("COL-01", "W150x14 I-Beam", "1080 mm", "48.5 kN", "zeta = 0.82", "VERIFIED"),
        ("COL-02", "W150x14 I-Beam", "1080 mm", "48.5 kN", "zeta = 0.82", "VERIFIED"),
        ("COL-03", "Tubular Box 80", "950 mm", "36.2 kN", "zeta = 0.94", "ACTIVE"),
        ("COL-04", "Tubular Box 80", "950 mm", "36.2 kN", "zeta = 0.94", "ACTIVE"),
        ("TRUSS-H", "K-Brace 50x50", "1868 mm", "62.0 kN", "Rigid Link", "LOCKED"),
        ("TRUSS-V", "Cantilever 60", "420 mm", "28.4 kN", "Damped 12Hz", "ONLINE"),
        ("BASE-01", "Anchor Baseplate", "240x240", "120.0 kN", "Ground ISO", "SECURED")
    ]
    for row_i, (pid, psec, ph, pyield, pdamp, pstat) in enumerate(pillar_data):
        ry = b1_y + 70 + row_i * 22
        ax.text(lp_x + 14, ry, pid, color='#00f5ff', fontsize=7.2, family='monospace', weight='bold')
        ax.text(lp_x + 90, ry, psec, color='#ffffff', fontsize=7.0, family='monospace')
        ax.text(lp_x + 175, ry, ph, color='#38bdf8', fontsize=7.0, family='monospace')
        ax.text(lp_x + 245, ry, pyield, color='#e2e8f0', fontsize=7.0, family='monospace')
        ax.text(lp_x + 335, ry, pdamp, color='#a855f7', fontsize=7.0, family='monospace')
        ax.text(lp_x + 405, ry, pstat, color='#10b981', fontsize=7.0, family='monospace', weight='bold')

    # Box 2: Spatial Viewport & Projection Matrix Calculus
    b2_y = 290
    b2_h = 240
    ax.add_patch(patches.Rectangle((lp_x, b2_y), lp_w, b2_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(lp_x + 14, b2_y + 20, "VIEWPORT PERSPECTIVE PROJECTION MATRIX (4x4)", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b2_y + 30, b2_y + 30], color='#00f5ff', lw=0.8)

    # 4x4 Matrix Formula Box
    matrix_lines = [
        r"|  2n/(r-l)       0        (r+l)/(r-l)       0    |",
        r"|     0        2n/(t-b)     (t+b)/(t-b)       0    |",
        r"|     0           0       -(f+n)/(f-n)   -2fn/(f-n) |",
        r"|     0           0            -1             0    |"
    ]
    for mi, ml in enumerate(matrix_lines):
        ax.text(lp_x + 22, b2_y + 55 + mi * 18, ml, color='#38bdf8', fontsize=7.5, family='monospace')

    ax.plot([lp_x + 8, lp_x + lp_w - 8], [b2_y + 135, b2_y + 135], color='#0e3a6a', lw=0.6)

    # Kinematics & Aspect Equations
    ax.text(lp_x + 14, b2_y + 155, "HARMONIC DAMPING & ASPECT RATIO CALCULUS:", color='#00f5ff',
            fontsize=7.5, weight='bold', family='monospace')
    ax.text(lp_x + 14, b2_y + 175, "m*(d²x/dt²) + c*(dx/dt) + k*x = F_cursor(t)", color='#ffffff',
            fontsize=7.8, family='monospace')
    ax.text(lp_x + 14, b2_y + 195, "Aspect Ratio: 1920 / 1080 = 16:9 = 1.7778", color='#94a3b8',
            fontsize=7.2, family='monospace')
    ax.text(lp_x + 14, b2_y + 215, "FOV: 2*arctan(tan(theta/2) / aspect) = 45.0° Vertical", color='#a855f7',
            fontsize=7.2, family='monospace')

    # Box 3: Damped Harmonic Oscillator Phase Space Curve
    b3_y = 544
    b3_h = 240
    ax.add_patch(patches.Rectangle((lp_x, b3_y), lp_w, b3_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(lp_x + 14, b3_y + 20, "DAMPED HARMONIC PHASE-SPACE OSCILLATION", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b3_y + 30, b3_y + 30], color='#00f5ff', lw=0.8)

    # Sub-plot spiral phase curve inside Box 3
    t_spiral = np.linspace(0, 10 * np.pi, 500)
    r_decay = np.exp(-0.12 * t_spiral)
    sp_x = (lp_x + lp_w/2) + 120 * r_decay * np.cos(t_spiral)
    sp_y = (b3_y + 135) + 65 * r_decay * np.sin(t_spiral)
    ax.plot(sp_x, sp_y, color='#00f5ff', lw=1.2)
    # Coordinate cross inside Box 3
    ax.plot([lp_x + 20, lp_x + lp_w - 20], [b3_y + 135, b3_y + 135], color='#0e3a6a', lw=0.8, ls=':')
    ax.plot([lp_x + lp_w/2, lp_x + lp_w/2], [b3_y + 45, b3_y + 225], color='#0e3a6a', lw=0.8, ls=':')
    ax.text(lp_x + lp_w - 60, b3_y + 130, "Position (x)", color='#64748b', fontsize=6.8, family='monospace')
    ax.text(lp_x + lp_w/2 + 5, b3_y + 55, "Velocity (v)", color='#64748b', fontsize=6.8, family='monospace')
    ax.text(lp_x + 14, b3_y + 225, "State Trajectory: Stable Node (zeta = 0.82, omega_0 = 14.5 rad/s)",
            color='#38bdf8', fontsize=7.0, family='monospace')

    # Box 4: Audio / NLP Kinetic Waveform FFT Spectrum
    b4_y = 798
    b4_h = 246
    ax.add_patch(patches.Rectangle((lp_x, b4_y), lp_w, b4_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(lp_x + 14, b4_y + 20, "AUDIO / NLP KINETIC WAVEFORM FFT SPECTRUM", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b4_y + 30, b4_y + 30], color='#00f5ff', lw=0.8)

    # FFT Frequency Response Bars (40 bars)
    for bi in range(40):
        bar_x = lp_x + 20 + bi * 10.5
        bh = 12 + 65 * np.sin(bi * 0.28) * np.cos(bi * 0.15)
        bh = max(6, min(105, abs(bh)))
        ax.add_patch(patches.Rectangle((bar_x, b4_y + 155 - bh), 7.5, bh,
                                       facecolor='#00f5ff' if bi < 24 else '#a855f7', alpha=0.85))
    ax.plot([lp_x + 15, lp_x + lp_w - 15], [b4_y + 155, b4_y + 155], color='#00f5ff', lw=1.0)
    ax.text(lp_x + 20, b4_y + 172, "0", color='#64748b', fontsize=6.5, family='monospace')
    ax.text(lp_x + 120, b4_y + 172, "500 Hz", color='#64748b', fontsize=6.5, family='monospace')
    ax.text(lp_x + 230, b4_y + 172, "1.5 kHz", color='#64748b', fontsize=6.5, family='monospace')
    ax.text(lp_x + 340, b4_y + 172, "4.0 kHz", color='#64748b', fontsize=6.5, family='monospace')
    ax.text(lp_x + 420, b4_y + 172, "12 kHz", color='#64748b', fontsize=6.5, family='monospace')

    ax.text(lp_x + 14, b4_y + 200, "MODULATION: DHO Kinetic Driver -> Particle Field Repulsion",
            color='#ffffff', fontsize=7.2, family='monospace')
    ax.text(lp_x + 14, b4_y + 220, "BANDWIDTH: 20 Hz - 20 kHz | LATENCY: 4.2 ms | BINS: 1024",
            color='#94a3b8', fontsize=7.0, family='monospace')

    # =========================================================================
    # RIGHT PANEL: THREE ORTHOGRAPHIC PROJECTIONS & MASTER TITLE BLOCK
    # =========================================================================
    rp_x = 1424
    rp_w = 460

    # Projection 1: TOP VIEW (PLAN PROJECTION)
    p1_y = 36
    p1_h = 240
    ax.add_patch(patches.Rectangle((rp_x, p1_y), rp_w, p1_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(rp_x + 14, p1_y + 20, "ORTHOGRAPHIC PROJECTION: TOP PLAN VIEW", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([rp_x, rp_x + rp_w], [p1_y + 30, p1_y + 30], color='#00f5ff', lw=0.8)

    # Top View Drawing: Outer Rectangle enclosure, 4 column positions, center core, right terminal
    tc_x = rp_x + 230
    tc_y = p1_y + 135
    # Viewport boundary
    ax.add_patch(patches.Rectangle((tc_x - 170, tc_y - 75), 340, 150, edgecolor='#00f5ff',
                                   facecolor='#061a38', lw=1.0, ls='--'))
    # 4 Corner Column Footings with Cross Hatches
    for cx_off, cy_off in [(-150, -60), (150, -60), (150, 60), (-150, 60)]:
        col_box = patches.Rectangle((tc_x + cx_off - 10, tc_y + cy_off - 10), 20, 20,
                                    edgecolor='#00f5ff', facecolor='#00f5ff', lw=1.0, alpha=0.9)
        ax.add_patch(col_box)
        # Centerlines
        ax.plot([tc_x + cx_off - 16, tc_x + cx_off + 16], [tc_y + cy_off, tc_y + cy_off],
                color='#38bdf8', lw=0.6, ls='-.')
        ax.plot([tc_x + cx_off, tc_x + cx_off], [tc_y + cy_off - 16, tc_y + cy_off + 16],
                color='#38bdf8', lw=0.6, ls='-.')
    # Center Core Target Circle
    c_circ = plt.Circle((tc_x - 30, tc_y), 32, color='#00f5ff', fill=False, lw=1.2, ls=':')
    ax.add_patch(c_circ)
    # Right Flight Deck Envelope in Top View
    ax.add_patch(patches.Rectangle((tc_x + 75, tc_y - 70), 85, 140, edgecolor='#a855f7',
                                   facecolor='#142852', lw=1.2, alpha=0.8))
    ax.text(tc_x + 117, tc_y, "FLIGHT DECK\n(W: 420mm)", color='#ffffff', fontsize=6.5,
            family='monospace', ha='center', va='center')
    # Top View Calipers
    cad_dim(tc_x - 170, tc_y - 82, tc_x + 170, tc_y - 82, '1868 mm CLEAR SPAN', offset=6, color='#38bdf8')
    cad_dim(tc_x + 180, tc_y - 75, tc_x + 180, tc_y + 75, '1080 mm', offset=-8, is_vert=True, color='#38bdf8')

    # Projection 2: FRONT ELEVATION
    p2_y = 290
    p2_h = 240
    ax.add_patch(patches.Rectangle((rp_x, p2_y), rp_w, p2_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(rp_x + 14, p2_y + 20, "ORTHOGRAPHIC PROJECTION: FRONT ELEVATION", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([rp_x, rp_x + rp_w], [p2_y + 30, p2_y + 30], color='#00f5ff', lw=0.8)

    fe_x = rp_x + 230
    fe_y = p2_y + 135
    # Ground Base Beam & Header Beam
    ax.plot([fe_x - 170, fe_x + 170], [fe_y + 75, fe_y + 75], color='#00f5ff', lw=2.2) # Ground
    ax.plot([fe_x - 170, fe_x + 170], [fe_y - 75, fe_y - 75], color='#00f5ff', lw=2.2) # Header
    # 2 Front Columns with I-Beam profile indication
    ax.add_patch(patches.Rectangle((fe_x - 160, fe_y - 75), 18, 150, edgecolor='#00f5ff', facecolor='#062046', lw=1.2))
    ax.add_patch(patches.Rectangle((fe_x + 142, fe_y - 75), 18, 150, edgecolor='#00f5ff', facecolor='#062046', lw=1.2))
    # Diagonal Cross-bracing in elevation
    ax.plot([fe_x - 142, fe_x + 142], [fe_y - 75, fe_y + 75], color='#00f5ff', lw=0.7, ls='--', alpha=0.5)
    ax.plot([fe_x - 142, fe_x + 142], [fe_y + 75, fe_y - 75], color='#00f5ff', lw=0.7, ls='--', alpha=0.5)
    # Floating Right Flight Deck Panel
    ax.add_patch(patches.Rectangle((fe_x + 55, fe_y - 65), 75, 130, edgecolor='#a855f7',
                                   facecolor='#0a3264', lw=1.2, alpha=0.85))
    ax.text(fe_x + 92, fe_y, "TERMINAL\n(H: 950mm)", color='#ffffff', fontsize=6.5,
            family='monospace', ha='center', va='center')
    # Front Elevation Calipers
    cad_dim(fe_x - 160, fe_y + 86, fe_x + 160, fe_y + 86, '1868 mm', offset=6, color='#38bdf8')
    cad_dim(fe_x - 175, fe_y - 75, fe_x - 175, fe_y + 75, '1080 mm', offset=8, is_vert=True, color='#38bdf8')

    # Projection 3: SIDE SECTION A-A (LATERAL PROFILE)
    p3_y = 544
    p3_h = 240
    ax.add_patch(patches.Rectangle((rp_x, p3_y), rp_w, p3_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(rp_x + 14, p3_y + 20, "ORTHOGRAPHIC SECTION: SIDE ELEVATION A-A", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([rp_x, rp_x + rp_w], [p3_y + 30, p3_y + 30], color='#00f5ff', lw=0.8)

    se_x = rp_x + 230
    se_y = p3_y + 105
    # Ground & Header
    ax.plot([se_x - 120, se_x + 120], [se_y + 55, se_y + 55], color='#00f5ff', lw=2.0)
    ax.plot([se_x - 120, se_x + 120], [se_y - 55, se_y - 55], color='#00f5ff', lw=2.0)
    # Side Columns (Front-to-back distance 600mm)
    ax.add_patch(patches.Rectangle((se_x - 110, se_y - 55), 16, 110, edgecolor='#00f5ff', facecolor='#062046', lw=1.0))
    ax.add_patch(patches.Rectangle((se_x + 94, se_y - 55), 16, 110, edgecolor='#00f5ff', facecolor='#062046', lw=1.0))
    # Diagonal Section Hatching (45 degrees)
    for h_off in np.linspace(-60, 60, 9):
        ax.plot([se_x + h_off - 15, se_x + h_off + 15], [se_y + 55, se_y + 30], color='#00f5ff', lw=0.6, alpha=0.6)
    # 15-degree Camera Incline Ray
    cam_incline_rad = np.radians(15)
    ax.plot([se_x - 100, se_x + 60], [se_y - 35, se_y - 35 + 160 * np.tan(cam_incline_rad)],
            color='#ec4899', lw=1.4, ls='--')
    ax.text(se_x + 25, se_y - 42, "15° DECLINATION", color='#ec4899', fontsize=7, family='monospace', weight='bold')
    cad_dim(se_x - 110, se_y + 64, se_x + 110, se_y + 64, 'D: 600 mm', offset=6, color='#38bdf8')

    # Tolerance Specification Box
    tol_box = patches.Rectangle((rp_x + 14, p3_y + 185), rp_w - 28, 42, edgecolor='#38bdf8',
                                facecolor='#051a36', lw=0.8)
    ax.add_patch(tol_box)
    ax.text(rp_x + 24, p3_y + 202, "TOLERANCE SPECIFICATIONS (ISO 2768-mK):", color='#38bdf8',
            fontsize=7, weight='bold', family='monospace')
    ax.text(rp_x + 24, p3_y + 218, "Linear: +/-0.002 mm | Angular: +/-10 arcsec | Stacking: Rigid 0.0 mm",
            color='#ffffff', fontsize=6.8, family='monospace')

    # =========================================================================
    # MASTER ENGINEERING CAD TITLE BLOCK (BOTTOM-RIGHT)
    # =========================================================================
    tb_y = 798
    tb_h = 246
    ax.add_patch(patches.Rectangle((rp_x, tb_y), rp_w, tb_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.8))
    # Horizontal dividing lines inside title block
    ax.plot([rp_x, rp_x + rp_w], [tb_y + 35, tb_y + 35], color='#00f5ff', lw=1.2)
    ax.plot([rp_x, rp_x + rp_w], [tb_y + 105, tb_y + 105], color='#00f5ff', lw=1.2)
    ax.plot([rp_x, rp_x + rp_w], [tb_y + 160, tb_y + 160], color='#00f5ff', lw=1.2)
    # Vertical dividing line inside title block
    ax.plot([rp_x + 270, rp_x + 270], [tb_y + 105, tb_y + tb_h], color='#00f5ff', lw=1.2)

    # Title Block Header
    ax.text(rp_x + rp_w/2, tb_y + 22, "COGNEVANCE TECHNOLOGIES - AI & MACHINE LEARNING",
            color='#94a3b8', fontsize=8.5, weight='bold', family='monospace', ha='center')

    # Blueprint Main Title
    ax.text(rp_x + 14, tb_y + 55, "MASTER ARCHITECTURAL CAD BLUEPRINT", color='#00f5ff',
            fontsize=10.5, weight='bold', family='monospace')
    ax.text(rp_x + 14, tb_y + 75, "3D CINEMATIC UI SKELETON & STRUCTURAL PILLARS V3.0",
            color='#ffffff', fontsize=8.5, weight='bold', family='monospace')
    ax.text(rp_x + 14, tb_y + 94, "PURE LOAD-BEARING SKELETON / ZERO SHADER METRIC SPECIFICATION",
            color='#38bdf8', fontsize=7.2, family='monospace')

    # Candidate & Role
    ax.text(rp_x + 14, tb_y + 124, "CANDIDATE: ANIKET", color='#ffffff', fontsize=8.5,
            family='monospace', weight='bold')
    ax.text(rp_x + 14, tb_y + 142, "ROLE: LEVEL 2 AI CHATBOT LEAD", color='#94a3b8',
            fontsize=7.2, family='monospace')

    # QA & Reviewer
    ax.text(rp_x + 282, tb_y + 124, "QA: MR. PANDA", color='#ffffff', fontsize=8.5,
            family='monospace', weight='bold')
    ax.text(rp_x + 282, tb_y + 142, "STATUS: SIGNED OFF", color='#10b981',
            fontsize=7.0, family='monospace', weight='bold')

    # ANSI 3rd Angle Projection Symbol in bottom left of title block
    sym_x, sym_y = rp_x + 36, tb_y + 195
    # Cone (trapezoid)
    ax.plot([sym_x - 16, sym_x + 8], [sym_y - 10, sym_y - 5], color='#00f5ff', lw=1.0)
    ax.plot([sym_x - 16, sym_x + 8], [sym_y + 10, sym_y + 5], color='#00f5ff', lw=1.0)
    ax.plot([sym_x - 16, sym_x - 16], [sym_y - 10, sym_y + 10], color='#00f5ff', lw=1.0)
    ax.plot([sym_x + 8, sym_x + 8], [sym_y - 5, sym_y + 5], color='#00f5ff', lw=1.0)
    # Concentric circles
    c1 = plt.Circle((sym_x + 28, sym_y), 5, color='#00f5ff', fill=False, lw=1.0)
    c2 = plt.Circle((sym_x + 28, sym_y), 10, color='#00f5ff', fill=False, lw=1.0)
    ax.add_patch(c1)
    ax.add_patch(c2)
    # Centerline through symbol
    ax.plot([sym_x - 22, sym_x + 44], [sym_y, sym_y], color='#38bdf8', lw=0.6, ls='-.')

    # Drawing Numbers & Sheet Info
    ax.text(rp_x + 90, tb_y + 185, "DWG: BP-UI-SKEL-V3.0", color='#00f5ff',
            fontsize=7.8, family='monospace', weight='bold')
    ax.text(rp_x + 90, tb_y + 205, "SCALE: 1:1 METRIC | SHT: 01/01", color='#94a3b8',
            fontsize=7.0, family='monospace')
    ax.text(rp_x + 90, tb_y + 225, "RES: 3840x2160 (4K CAD DENSITY)", color='#38bdf8',
            fontsize=6.8, family='monospace')

    ax.text(rp_x + 282, tb_y + 185, "REV: E4 (FINAL)", color='#00f5ff',
            fontsize=7.8, family='monospace', weight='bold')
    ax.text(rp_x + 282, tb_y + 205, "DATE: 2026-11-30", color='#94a3b8',
            fontsize=7.0, family='monospace')
    ax.text(rp_x + 282, tb_y + 225, "ENV: 3D HUD MATRIX", color='#e2e8f0',
            fontsize=6.8, family='monospace')

    # Save to both artifact directory and static renders
    plt.tight_layout(pad=0)
    artifact_path = r"C:\Users\as712\.gemini\antigravity\brain\947f355e-0e8c-4e72-b919-511478da5766\master_ui_cad_blueprint_isometric_v3.png"
    scratch_path = r"C:\Users\as712\.gemini\antigravity\scratch\cognevance_AIChatbot\static\renders\master_ui_cad_blueprint_isometric_v3.png"
    os.makedirs(os.path.dirname(scratch_path), exist_ok=True)

    plt.savefig(artifact_path, facecolor='#041126', edgecolor='none', dpi=200)
    plt.savefig(scratch_path, facecolor='#041126', edgecolor='none', dpi=200)
    plt.close()
    print("SUCCESS: Master 3D Isometric CAD UI Blueprint Generated Successfully!")

if __name__ == "__main__":
    create_master_ui_cad_blueprint()
