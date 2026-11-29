"""
Master CAD Blueprint Generator: True 3D Volumetric UI Construct & Spatial Material Architecture V5.0
Candidate: Aniket | QA & Architecture: Mr. Panda | Cognevance Technologies
Generates an ultra-dense, authentic 3D Volumetric Object CAD Engineering Blueprint.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os

def create_true_3d_ui_cad_blueprint():
    # 16:9 4K High-Resolution Canvas (19.2 x 10.8 inches @ 200 DPI = 3840 x 2160)
    fig, ax = plt.subplots(figsize=(19.2, 10.8), dpi=200)
    fig.patch.set_facecolor('#030b1c')
    ax.set_facecolor('#030b1c')
    ax.set_xlim(0, 1920)
    ax.set_ylim(1080, 0) # Inverted Y for standard engineering CAD drafting
    ax.axis('off')

    # 1. Fine Engineering Blueprint Grid
    for x in range(0, 1921, 20):
        lw = 0.5 if x % 100 == 0 else 0.15
        alpha = 0.35 if x % 100 == 0 else 0.12
        color = '#00f5ff' if x % 100 == 0 else '#092548'
        ax.plot([x, x], [0, 1080], color=color, linewidth=lw, alpha=alpha, zorder=1)
    for y in range(0, 1081, 20):
        lw = 0.5 if y % 100 == 0 else 0.15
        alpha = 0.35 if y % 100 == 0 else 0.12
        color = '#00f5ff' if y % 100 == 0 else '#092548'
        ax.plot([0, 1920], [y, y], color=color, linewidth=lw, alpha=alpha, zorder=1)

    # 2. Outer Technical Border Frame with Millimeter Ticks & Coordinate Zones
    bm, im = 16, 24
    ax.plot([bm, 1920 - bm, 1920 - bm, bm, bm],
            [bm, bm, 1080 - bm, 1080 - bm, bm],
            color='#00f5ff', linewidth=1.8, zorder=2)
    ax.plot([im, 1920 - im, 1920 - im, im, im],
            [im, im, 1080 - im, 1080 - im, im],
            color='#00f5ff', linewidth=0.8, alpha=0.7, zorder=2)

    # Millimeter Ruler Ticks
    for x in range(bm, 1920 - bm + 1, 10):
        h = 5 if x % 50 == 0 else (3 if x % 20 == 0 else 1.5)
        ax.plot([x, x], [bm, bm + h], color='#00f5ff', linewidth=0.5, alpha=0.8)
        ax.plot([x, x], [1080 - bm, 1080 - bm - h], color='#00f5ff', linewidth=0.5, alpha=0.8)
    for y in range(bm, 1080 - bm + 1, 10):
        w = 5 if y % 50 == 0 else (3 if y % 20 == 0 else 1.5)
        ax.plot([bm, bm + w], [y, y], color='#00f5ff', linewidth=0.5, alpha=0.8)
        ax.plot([1920 - bm, 1920 - bm - w], [y, y], color='#00f5ff', linewidth=0.5, alpha=0.8)

    # Coordinate Zones (A-L, 1-10)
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

    # =========================================================================
    # 3D PERSPECTIVE MATHEMATICAL CAMERA ENGINE
    # =========================================================================
    # Screen center for 3D viewport
    scr_cx, scr_cy = 930, 520
    # Camera settings: Yaw 35 deg, Pitch 24 deg, Roll 0 deg
    yaw = np.radians(35)
    pitch = np.radians(24)
    cam_dist = 1100
    focal = 900

    cos_y, sin_y = np.cos(yaw), np.sin(yaw)
    cos_p, sin_p = np.cos(pitch), np.sin(pitch)

    def to_3d(x, y, z):
        # World space: X = right, Y = forward (depth), Z = up
        # 1. Rotate Yaw around Z
        x1 = x * cos_y - y * sin_y
        y1 = x * sin_y + y * cos_y
        z1 = z
        # 2. Rotate Pitch around X
        x2 = x1
        y2 = y1 * cos_p - z1 * sin_p
        z2 = y1 * sin_p + z1 * cos_p
        # 3. Perspective projection
        depth = y2 + cam_dist
        if depth <= 10:
            depth = 10
        factor = focal / depth
        sx = scr_cx + x2 * factor
        sy = scr_cy - z2 * factor # Screen Y increases downwards
        return sx, sy

    # Helper to plot 3D line
    def plot_3d(pts, color='#00f5ff', lw=1.0, ls='-', alpha=1.0, zorder=5):
        s_pts = [to_3d(p[0], p[1], p[2]) for p in pts]
        xs = [p[0] for p in s_pts]
        ys = [p[1] for p in s_pts]
        ax.plot(xs, ys, color=color, lw=lw, ls=ls, alpha=alpha, zorder=zorder)

    # Helper to plot 3D polygon patch
    def fill_3d(pts, face_c='#062046', edge_c='#00f5ff', lw=1.0, alpha=0.5, zorder=4):
        s_pts = [to_3d(p[0], p[1], p[2]) for p in pts]
        xs = [p[0] for p in s_pts]
        ys = [p[1] for p in s_pts]
        ax.fill(xs, ys, color=face_c, alpha=alpha, zorder=zorder)
        ax.plot(xs + [xs[0]], ys + [ys[0]], color=edge_c, lw=lw, zorder=zorder+1)

    # =========================================================================
    # CENTERPIECE: 3D VOLUMETRIC UI CONSTRUCT & STRUCTURAL PILLARS
    # =========================================================================

    # 1. 3D Spatial Floor Grid (Ground Plane at Z = -200)
    for gr_x in range(-500, 501, 100):
        plot_3d([(gr_x, -500, -200), (gr_x, 500, -200)], color='#0e3a6a', lw=0.5, alpha=0.35, zorder=2)
    for gr_y in range(-500, 501, 100):
        plot_3d([(-500, gr_y, -200), (500, gr_y, -200)], color='#0e3a6a', lw=0.5, alpha=0.35, zorder=2)

    # Concentric ground boundary rings
    theta_g = np.linspace(0, 2*np.pi, 72)
    for rg in [200, 350, 500]:
        r_pts = [(rg * np.cos(t), rg * np.sin(t), -200) for t in theta_g]
        plot_3d(r_pts + [r_pts[0]], color='#00f5ff', lw=0.6, ls=':', alpha=0.4, zorder=2)

    # 2. Four Heavy 3D Load-Bearing Pillars / Columns (खंभे)
    # Footprint corners: (+/- 360, +/- 260), Height: Z from -200 to +240 (440mm high)
    col_coords = [(-360, -260), (360, -260), (360, 260), (-360, 260)]
    col_w = 28 # Column cross-section width

    for ci, (col_x, col_y) in enumerate(col_coords):
        # 3D Baseplate Flange at Z = -200
        bp_w = 45
        b_pts = [
            (col_x - bp_w, col_y - bp_w, -200),
            (col_x + bp_w, col_y - bp_w, -200),
            (col_x + bp_w, col_y + bp_w, -200),
            (col_x - bp_w, col_y + bp_w, -200)
        ]
        fill_3d(b_pts, face_c='#072044', edge_c='#00f5ff', lw=1.2, alpha=0.85, zorder=3)

        # 4 Vertical Column Chords (Box / I-Beam geometry)
        c_corners = [
            (col_x - col_w/2, col_y - col_w/2),
            (col_x + col_w/2, col_y - col_w/2),
            (col_x + col_w/2, col_y + col_w/2),
            (col_x - col_w/2, col_y + col_w/2)
        ]
        for (ccx, ccy) in c_corners:
            plot_3d([(ccx, ccy, -200), (ccx, ccy, 240)], color='#00f5ff', lw=1.2, zorder=4)

        # Top Capital / Mounting Bracket Plate at Z = 240
        t_pts = [
            (col_x - bp_w, col_y - bp_w, 240),
            (col_x + bp_w, col_y - bp_w, 240),
            (col_x + bp_w, col_y + bp_w, 240),
            (col_x - bp_w, col_y + bp_w, 240)
        ]
        fill_3d(t_pts, face_c='#0c3260', edge_c='#00f5ff', lw=1.2, alpha=0.9, zorder=5)

        # Diagonal K-Truss Lattice Bracing between columns
        if ci < 3:
            nxt_x, nxt_y = col_coords[ci+1]
            mid_z = 20
            plot_3d([(col_x, col_y, -200), ((col_x+nxt_x)/2, (col_y+nxt_y)/2, mid_z)],
                    color='#38bdf8', lw=0.7, ls='--', alpha=0.55, zorder=3)
            plot_3d([(col_x, col_y, 240), ((col_x+nxt_x)/2, (col_y+nxt_y)/2, mid_z)],
                    color='#38bdf8', lw=0.7, ls='--', alpha=0.55, zorder=3)
            plot_3d([(nxt_x, nxt_y, -200), ((col_x+nxt_x)/2, (col_y+nxt_y)/2, mid_z)],
                    color='#38bdf8', lw=0.7, ls='--', alpha=0.55, zorder=3)
            plot_3d([(nxt_x, nxt_y, 240), ((col_x+nxt_x)/2, (col_y+nxt_y)/2, mid_z)],
                    color='#38bdf8', lw=0.7, ls='--', alpha=0.55, zorder=3)

    # Perimeter Top Ring Header Trusses
    top_perim = [(cx, cy, 240) for (cx, cy) in col_coords]
    plot_3d(top_perim + [top_perim[0]], color='#00f5ff', lw=1.8, zorder=5)

    # 3. 3D Cylindrical Curved Panoramic Cockpit UI Shell (Volumetric Canopy)
    # Radius R = 320mm, Angle from -70 to +70 deg, Height Z from -140 to +160
    ang_span = np.linspace(np.radians(-70), np.radians(70), 25)
    z_span = np.linspace(-140, 160, 7)
    r_shell = 320

    # Horizontal Curvature Ribs
    for zh in z_span:
        rib_pts = [(r_shell * np.sin(a), -r_shell * np.cos(a) + 120, zh) for a in ang_span]
        plot_3d(rib_pts, color='#00f5ff' if zh in [-140, 160] else '#38bdf8',
                lw=1.5 if zh in [-140, 160] else 0.7, alpha=0.85, zorder=6)

    # Vertical Frame Struts across the canopy
    for a in ang_span[::4]:
        strut_pts = [(r_shell * np.sin(a), -r_shell * np.cos(a) + 120, zh) for zh in z_span]
        plot_3d(strut_pts, color='#00f5ff', lw=1.0, alpha=0.75, zorder=6)

    # 4. Volumetric 3D Floating UI Panels with Extruded Thickness
    # Left Telemetry Wing (-60 to -15 deg), Center Visor (-15 to +15 deg), Right Flight Deck (+15 to +60 deg)
    panels_3d = [
        ("LEFT TELEMETRY WING", np.radians(-65), np.radians(-20), '#051f40', '#00f5ff'),
        ("CENTER VISOR HUD", np.radians(-16), np.radians(16), '#082a56', '#ffffff'),
        ("RIGHT FLIGHT DECK", np.radians(20), np.radians(65), '#051f40', '#00f5ff')
    ]

    for p_label, a_start, a_end, f_col, e_col in panels_3d:
        p_sub_ang = np.linspace(a_start, a_end, 10)
        # Inner Face (R = 305mm)
        inner_top = [(305 * np.sin(a), -305 * np.cos(a) + 120, 140) for a in p_sub_ang]
        inner_bot = [(305 * np.sin(a), -305 * np.cos(a) + 120, -120) for a in reversed(p_sub_ang)]
        # Outer Face (R = 325mm)
        outer_top = [(325 * np.sin(a), -325 * np.cos(a) + 120, 140) for a in p_sub_ang]
        outer_bot = [(325 * np.sin(a), -325 * np.cos(a) + 120, -120) for a in reversed(p_sub_ang)]

        # Translucent front quad fill
        fill_pts = inner_top + inner_bot
        fill_3d(fill_pts, face_c=f_col, edge_c=e_col, lw=1.4, alpha=0.6, zorder=7)

        # Extruded 3D Top Bezel Edge connecting inner to outer
        bezel_pts = inner_top + list(reversed(outer_top))
        fill_3d(bezel_pts, face_c='#0a3264', edge_c=e_col, lw=1.0, alpha=0.8, zorder=7)

    # 5. Central 3D Quantum Neural Core Sphere & Triple Gimbal Rings in 3D Space
    # Position: (0, 0, 0) in 3D coordinate space
    # 3D Concentric Spheres (Latitude & Longitude Rings)
    core_radii = [45, 80, 125]
    for cr in core_radii:
        # Longitude rings (rotating around Z)
        for phi_deg in [0, 45, 90, 135]:
            phi = np.radians(phi_deg)
            lat_t = np.linspace(0, 2*np.pi, 48)
            sph_pts = [(cr * np.sin(t) * np.cos(phi), cr * np.sin(t) * np.sin(phi), cr * np.cos(t)) for t in lat_t]
            plot_3d(sph_pts, color='#00f5ff' if cr == 125 else '#38bdf8',
                    lw=1.0 if cr == 125 else 0.6, ls='-' if cr == 125 else ':', alpha=0.7, zorder=8)
        # Latitude equator ring
        eq_pts = [(cr * np.cos(t), cr * np.sin(t), 0) for t in lat_t]
        plot_3d(eq_pts, color='#00f5ff', lw=1.2, zorder=8)

    # Center Nucleus Glowing Vertex
    core_scr = to_3d(0, 0, 0)
    ax.scatter(*core_scr, color='#ffffff', s=80, zorder=10)
    ax.text(core_scr[0] + 30, core_scr[1] - 18, "3D QUANTUM NEURAL CORE (4 COAXIAL RINGS)",
            color='#ffffff', fontsize=7.2, weight='bold', family='monospace', va='center')

    # Three 3D Mechanical Gimbal Rings (Thick Torus Profiles)
    # Ring 1: Roll Ring (XY plane tilted by 15 deg)
    t_gim = np.linspace(0, 2*np.pi, 64)
    r_g1 = 160
    g1_pts = [(r_g1 * np.cos(t), r_g1 * np.sin(t) * np.cos(np.radians(15)), r_g1 * np.sin(t) * np.sin(np.radians(15))) for t in t_gim]
    plot_3d(g1_pts + [g1_pts[0]], color='#00f5ff', lw=2.2, zorder=9)

    # Ring 2: Pitch Ring (YZ plane tilted by 25 deg)
    r_g2 = 185
    g2_pts = [(r_g2 * np.sin(t) * np.sin(np.radians(25)), r_g2 * np.cos(t), r_g2 * np.sin(t) * np.cos(np.radians(25))) for t in t_gim]
    plot_3d(g2_pts + [g2_pts[0]], color='#a855f7', lw=2.0, zorder=9)

    # Ring 3: Yaw Ring (XZ plane tilted by 30 deg)
    r_g3 = 210
    g3_pts = [(r_g3 * np.cos(t), r_g3 * np.sin(t) * np.sin(np.radians(30)), r_g3 * np.sin(t) * np.cos(np.radians(30))) for t in t_gim]
    plot_3d(g3_pts + [g3_pts[0]], color='#ec4899', lw=1.8, ls='--', zorder=9)

    # 3D Mechanical Cylindrical Axle Bosses (Hinges connecting gimbals)
    for bx, by, bz in [(r_g1, 0, 0), (-r_g1, 0, 0), (0, r_g2, 0), (0, -r_g2, 0)]:
        boss_scr = to_3d(bx, by, bz)
        circ = plt.Circle(boss_scr, 7, color='#00f5ff', fill=True, zorder=11)
        ax.add_patch(circ)

    # 6. Radial 360-degree 3D Cursor Collision Ray Vectors
    for r_ang in np.linspace(0, 2*np.pi, 16, endpoint=False):
        for z_ang in [-np.pi/4, 0, np.pi/4]:
            rx = 260 * np.cos(r_ang) * np.cos(z_ang)
            ry = 260 * np.sin(r_ang) * np.cos(z_ang)
            rz = 260 * np.sin(z_ang)
            plot_3d([(0, 0, 0), (rx, ry, rz)], color='#38bdf8', lw=0.6, ls=':', alpha=0.45, zorder=7)

    # 3D Coordinate Axis Legend in 3D Space
    ax_origin = (-440, -340, -180)
    ax_len = 110
    plot_3d([ax_origin, (ax_origin[0] + ax_len, ax_origin[1], ax_origin[2])], color='#00f5ff', lw=2.0, zorder=12)
    ax.text(*to_3d(ax_origin[0] + ax_len + 20, ax_origin[1], ax_origin[2]), "+X [WIDTH]", color='#00f5ff', fontsize=7.2, family='monospace', weight='bold')

    plot_3d([ax_origin, (ax_origin[0], ax_origin[1] + ax_len, ax_origin[2])], color='#38bdf8', lw=2.0, zorder=12)
    ax.text(*to_3d(ax_origin[0], ax_origin[1] + ax_len + 20, ax_origin[2]), "+Y [DEPTH]", color='#38bdf8', fontsize=7.2, family='monospace', weight='bold')

    plot_3d([ax_origin, (ax_origin[0], ax_origin[1], ax_origin[2] + ax_len)], color='#a855f7', lw=2.0, zorder=12)
    ax.text(*to_3d(ax_origin[0], ax_origin[1], ax_origin[2] + ax_len + 20), "+Z [ELEVATION]", color='#a855f7', fontsize=7.2, family='monospace', weight='bold')

    # Centerpiece Title Banner
    ax.text(scr_cx, 48, "MASTER 3D VOLUMETRIC UI SKELETON & MULTI-MATERIAL CONSTRUCT",
            color='#00f5ff', fontsize=12, weight='bold', family='monospace', ha='center')
    ax.text(scr_cx, 68, "3D CURVED CANOPY COCKPIT | 4 LOAD-BEARING I-BEAM PILLARS | TRIPLE GIMBAL QUANTUM CORE V5.0",
            color='#94a3b8', fontsize=8, family='monospace', ha='center')

    # Pillar Callout Annotations
    p_call = to_3d(-360, -260, 140)
    ax.annotate('STRUCTURAL PILLAR COL-01 (HEAVY I-BEAM)', xy=p_call,
                xytext=(p_call[0] - 60, p_call[1] - 80),
                arrowprops=dict(facecolor='#00f5ff', edgecolor='#00f5ff', arrowstyle='->', lw=1.2),
                color='#00f5ff', fontsize=7.5, family='monospace', weight='bold', ha='right')

    # =========================================================================
    # LEFT PANEL: MATERIAL REGISTERS, FRESNEL OPTICS & BRDF CALCULUS
    # =========================================================================
    lp_x = 36
    lp_w = 460

    # Box 1: Material Specification Register Table
    b1_y = 36
    b1_h = 240
    ax.add_patch(patches.Rectangle((lp_x, b1_y), lp_w, b1_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(lp_x + 14, b1_y + 20, "3D UI MATERIAL SPECIFICATION REGISTER", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b1_y + 30, b1_y + 30], color='#00f5ff', lw=0.8)

    ax.text(lp_x + 10, b1_y + 44, "MAT ID", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.text(lp_x + 65, b1_y + 44, "MATERIAL NAME", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.text(lp_x + 205, b1_y + 44, "IOR (n)", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.text(lp_x + 258, b1_y + 44, "ROUGH", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.text(lp_x + 310, b1_y + 44, "TRANSMIT", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.text(lp_x + 372, b1_y + 44, "APPLICATION", color='#94a3b8', fontsize=6.8, weight='bold', family='monospace')
    ax.plot([lp_x + 8, lp_x + lp_w - 8], [b1_y + 50, b1_y + 50], color='#0e3a6a', lw=0.6)

    materials_data = [
        ("MAT-01", "Frosted Aerogel Glass", "1.450", "0.08", "88.0%", "3D Canopy Shell"),
        ("MAT-02", "Brushed Dark Titanium", "2.160", "0.22", "0.0%", "4 Pillars/Truss"),
        ("MAT-03", "Cyan Phosphor Film", "1.620", "0.02", "94.5%", "Holographic HUD"),
        ("MAT-04", "Fluoropolymer AR Layer", "1.340", "0.01", "99.4%", "Anti-Reflect"),
        ("MAT-05", "Carbon Fiber Matrix", "1.780", "0.45", "0.0%", "Base Chassis"),
        ("MAT-06", "Liquid Crystal SLM", "1.520", "0.05", "82.0%", "Dynamic Cockpit"),
        ("MAT-07", "Silica Waveguide Core", "1.460", "0.00", "99.8%", "Quantum Bus")
    ]
    for mi, (mid, mname, mior, mrough, mtrans, mapp) in enumerate(materials_data):
        my = b1_y + 68 + mi * 23
        ax.text(lp_x + 10, my, mid, color='#00f5ff', fontsize=7.0, family='monospace', weight='bold')
        ax.text(lp_x + 65, my, mname, color='#ffffff', fontsize=6.8, family='monospace')
        ax.text(lp_x + 205, my, mior, color='#38bdf8', fontsize=6.8, family='monospace')
        ax.text(lp_x + 258, my, mrough, color='#e2e8f0', fontsize=6.8, family='monospace')
        ax.text(lp_x + 310, my, mtrans, color='#10b981', fontsize=6.8, family='monospace')
        ax.text(lp_x + 372, my, mapp, color='#a855f7', fontsize=6.8, family='monospace')

    # Box 2: 3D Perspective Projection & Spatial Transformation Matrix
    b2_y = 290
    b2_h = 240
    ax.add_patch(patches.Rectangle((lp_x, b2_y), lp_w, b2_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(lp_x + 14, b2_y + 20, "3D SPATIAL PROJECTION & EULER ROTATION MATRIX", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b2_y + 30, b2_y + 30], color='#00f5ff', lw=0.8)

    rot_lines = [
        r"R_yaw(psi)   = [ cos(psi) -sin(psi)   0 ]",
        r"                [ sin(psi)  cos(psi)   0 ]",
        r"                [    0          0      1 ]",
        r"R_pitch(theta)= [    1          0      0 ]",
        r"                [    0   cos(theta) -sin(theta) ]",
        r"                [    0   sin(theta)  cos(theta) ]"
    ]
    for ri, rl in enumerate(rot_lines):
        ax.text(lp_x + 18, b2_y + 50 + ri * 16, rl, color='#38bdf8', fontsize=7.0, family='monospace')

    ax.plot([lp_x + 8, lp_x + lp_w - 8], [b2_y + 155, b2_y + 155], color='#0e3a6a', lw=0.6)
    ax.text(lp_x + 14, b2_y + 175, "3D CAMERA MATRIX: Extrinsics [R|t] * Intrinsics K", color='#00f5ff',
            fontsize=7.5, weight='bold', family='monospace')
    ax.text(lp_x + 14, b2_y + 195, "focal = 900mm | cam_dist = 1100mm | FOV = 60.0° Horizontal",
            color='#ffffff', fontsize=7.2, family='monospace')
    ax.text(lp_x + 14, b2_y + 215, "SPATIAL RESOLUTION: 3840 x 2160 (4K VOLUMETRIC PRECISION)",
            color='#a855f7', fontsize=7.2, family='monospace')

    # Box 3: Damped Harmonic Oscillator Phase Space Curve
    b3_y = 544
    b3_h = 240
    ax.add_patch(patches.Rectangle((lp_x, b3_y), lp_w, b3_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(lp_x + 14, b3_y + 20, "DAMPED HARMONIC PHASE-SPACE OSCILLATION", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b3_y + 30, b3_y + 30], color='#00f5ff', lw=0.8)

    t_spiral = np.linspace(0, 10 * np.pi, 500)
    r_decay = np.exp(-0.12 * t_spiral)
    sp_x = (lp_x + lp_w/2) + 120 * r_decay * np.cos(t_spiral)
    sp_y = (b3_y + 135) + 65 * r_decay * np.sin(t_spiral)
    ax.plot(sp_x, sp_y, color='#00f5ff', lw=1.2)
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

    ax.text(lp_x + 14, b4_y + 200, "MODULATION: 3D DHO Kinetic Driver -> Particle Field Repulsion",
            color='#ffffff', fontsize=7.2, family='monospace')
    ax.text(lp_x + 14, b4_y + 220, "BANDWIDTH: 20 Hz - 20 kHz | LATENCY: 4.2 ms | BINS: 1024",
            color='#94a3b8', fontsize=7.0, family='monospace')

    # =========================================================================
    # RIGHT PANEL: ORTHOGRAPHIC 3-VIEWS & MASTER TITLE BLOCK
    # =========================================================================
    rp_x = 1424
    rp_w = 460

    # Projection 1: TOP PLAN VIEW (3D Cockpit Footprint)
    p1_y = 36
    p1_h = 240
    ax.add_patch(patches.Rectangle((rp_x, p1_y), rp_w, p1_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(rp_x + 14, p1_y + 20, "ORTHOGRAPHIC 3D PROJECTION: TOP PLAN VIEW", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([rp_x, rp_x + rp_w], [p1_y + 30, p1_y + 30], color='#00f5ff', lw=0.8)

    tc_x = rp_x + 230
    tc_y = p1_y + 135
    # Curved Cockpit Arc in Top View (R = 120px)
    arc_t = np.linspace(np.radians(-70), np.radians(70), 30)
    arc_x = tc_x + 110 * np.sin(arc_t)
    arc_y = tc_y - 110 * np.cos(arc_t) + 70
    ax.plot(arc_x, arc_y, color='#00f5ff', lw=2.0)
    # Outer Bezel Arc
    arc_x2 = tc_x + 125 * np.sin(arc_t)
    arc_y2 = tc_y - 125 * np.cos(arc_t) + 70
    ax.plot(arc_x2, arc_y2, color='#38bdf8', lw=1.0, ls='--')

    # 4 Pillar Footings in Top View
    for px, py in [(-130, -55), (130, -55), (130, 65), (-130, 65)]:
        ax.add_patch(patches.Rectangle((tc_x + px - 10, tc_y + py - 10), 20, 20,
                                       edgecolor='#00f5ff', facecolor='#00f5ff', lw=1.0, alpha=0.9))
        ax.plot([tc_x + px - 16, tc_x + px + 16], [tc_y + py, tc_y + py], color='#38bdf8', lw=0.6, ls='-.')
        ax.plot([tc_x + px, tc_x + px], [tc_y + py - 16, tc_y + py + 16], color='#38bdf8', lw=0.6, ls='-.')

    # Center Core Target
    c_circ = plt.Circle((tc_x, tc_y + 35), 26, color='#00f5ff', fill=False, lw=1.2, ls=':')
    ax.add_patch(c_circ)
    ax.scatter(tc_x, tc_y + 35, color='#ffffff', s=25)
    ax.text(tc_x, tc_y + 35 - 12, "CORE CENTER", color='#ffffff', fontsize=6.5, family='monospace', ha='center')

    # Projection 2: FRONT ELEVATION
    p2_y = 290
    p2_h = 240
    ax.add_patch(patches.Rectangle((rp_x, p2_y), rp_w, p2_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(rp_x + 14, p2_y + 20, "ORTHOGRAPHIC 3D PROJECTION: FRONT ELEVATION", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([rp_x, rp_x + rp_w], [p2_y + 30, p2_y + 30], color='#00f5ff', lw=0.8)

    fe_x = rp_x + 230
    fe_y = p2_y + 135
    # Base ground & header beam
    ax.plot([fe_x - 150, fe_x + 150], [fe_y + 70, fe_y + 70], color='#00f5ff', lw=2.0)
    ax.plot([fe_x - 150, fe_x + 150], [fe_y - 70, fe_y - 70], color='#00f5ff', lw=2.0)
    # Front 2 Columns
    ax.add_patch(patches.Rectangle((fe_x - 140, fe_y - 70), 18, 140, edgecolor='#00f5ff', facecolor='#062046', lw=1.2))
    ax.add_patch(patches.Rectangle((fe_x + 122, fe_y - 70), 18, 140, edgecolor='#00f5ff', facecolor='#062046', lw=1.2))
    # Canopy profile in elevation
    ax.plot([fe_x - 100, fe_x, fe_x + 100], [fe_y + 40, fe_y - 50, fe_y + 40], color='#00f5ff', lw=1.8)
    # Central Gimbal Circle in elevation
    c_gim_fe = plt.Circle((fe_x, fe_y - 5), 40, color='#a855f7', fill=False, lw=1.4)
    ax.add_patch(c_gim_fe)

    # Projection 3: SIDE ELEVATION A-A (LATERAL PROFILE)
    p3_y = 544
    p3_h = 240
    ax.add_patch(patches.Rectangle((rp_x, p3_y), rp_w, p3_h, edgecolor='#00f5ff',
                                   facecolor='#030f24', lw=1.2, alpha=0.9))
    ax.text(rp_x + 14, p3_y + 20, "ORTHOGRAPHIC 3D SECTION: SIDE ELEVATION A-A", color='#00f5ff',
            fontsize=8.5, weight='bold', family='monospace')
    ax.plot([rp_x, rp_x + rp_w], [p3_y + 30, p3_y + 30], color='#00f5ff', lw=0.8)

    se_x = rp_x + 230
    se_y = p3_y + 110
    # Ground & Header
    ax.plot([se_x - 120, se_x + 120], [se_y + 60, se_y + 60], color='#00f5ff', lw=2.0)
    ax.plot([se_x - 120, se_x + 120], [se_y - 60, se_y - 60], color='#00f5ff', lw=2.0)
    # Side Columns (Front and Rear)
    ax.add_patch(patches.Rectangle((se_x - 110, se_y - 60), 16, 120, edgecolor='#00f5ff', facecolor='#062046', lw=1.0))
    ax.add_patch(patches.Rectangle((se_x + 94, se_y - 60), 16, 120, edgecolor='#00f5ff', facecolor='#062046', lw=1.0))
    # Diagonal Section Hatching
    for h_off in np.linspace(-60, 60, 9):
        ax.plot([se_x + h_off - 15, se_x + h_off + 15], [se_y + 60, se_y + 35], color='#00f5ff', lw=0.6, alpha=0.6)
    # 24-degree Camera Inclination Ray
    ax.plot([se_x - 90, se_x + 80], [se_y - 40, se_y - 40 + 170 * np.tan(np.radians(24))],
            color='#ec4899', lw=1.4, ls='--')
    ax.text(se_x + 25, se_y - 48, "24° PITCH RAY", color='#ec4899', fontsize=7, family='monospace', weight='bold')

    # Tolerance Specification Box
    tol_box = patches.Rectangle((rp_x + 14, p3_y + 185), rp_w - 28, 42, edgecolor='#38bdf8',
                                facecolor='#051a36', lw=0.8)
    ax.add_patch(tol_box)
    ax.text(rp_x + 24, p3_y + 202, "3D METRIC TOLERANCES (ISO 2768-mK):", color='#38bdf8',
            fontsize=7, weight='bold', family='monospace')
    ax.text(rp_x + 24, p3_y + 218, "Linear: +/-0.002 mm | Angular: +/-10 arcsec | Volumetric: Zero Drift",
            color='#ffffff', fontsize=6.8, family='monospace')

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
    ax.text(rp_x + 14, tb_y + 75, "TRUE 3D VOLUMETRIC UI SKELETON & MATERIAL CONSTRUCT",
            color='#ffffff', fontsize=8.2, weight='bold', family='monospace')
    ax.text(rp_x + 14, tb_y + 94, "CURVED PANORAMIC COCKPIT / 4 I-BEAM PILLARS V5.0",
            color='#38bdf8', fontsize=7.2, family='monospace')

    # Candidate & Role
    ax.text(rp_x + 14, tb_y + 124, "CANDIDATE: ANIKET", color='#ffffff', fontsize=8.5,
            family='monospace', weight='bold')
    ax.text(rp_x + 14, tb_y + 142, "ROLE: LEVEL 2 AI CHATBOT LEAD", color='#94a3b8',
            fontsize=7.2, family='monospace')

    # QA & Reviewer
    ax.text(rp_x + 282, tb_y + 124, "QA: MR. PANDA", color='#ffffff', fontsize=8.5,
            family='monospace', weight='bold')
    ax.text(rp_x + 282, tb_y + 142, "STATUS: ARCHITECTURALLY SIGNED OFF", color='#10b981',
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
    ax.text(rp_x + 90, tb_y + 185, "DWG: BP-UI-3D-V5.0", color='#00f5ff',
            fontsize=7.8, family='monospace', weight='bold')
    ax.text(rp_x + 90, tb_y + 205, "SCALE: 1:1 METRIC | SHT: 01/01", color='#94a3b8',
            fontsize=7.0, family='monospace')
    ax.text(rp_x + 90, tb_y + 225, "RES: 3840x2160 (4K VOLUMETRIC CAD)", color='#38bdf8',
            fontsize=6.8, family='monospace')

    ax.text(rp_x + 282, tb_y + 185, "REV: G1 (TRUE 3D MASTER)", color='#00f5ff',
            fontsize=7.8, family='monospace', weight='bold')
    ax.text(rp_x + 282, tb_y + 205, "DATE: 2026-11-30", color='#94a3b8',
            fontsize=7.0, family='monospace')
    ax.text(rp_x + 282, tb_y + 225, "ENV: THREE.JS 3D HUD MATRIX", color='#e2e8f0',
            fontsize=6.8, family='monospace')

    # Save blueprint
    plt.tight_layout(pad=0)
    artifact_path = r"C:\Users\as712\.gemini\antigravity\brain\947f355e-0e8c-4e72-b919-511478da5766\master_true_3d_ui_cad_blueprint_v5.png"
    scratch_path = r"C:\Users\as712\.gemini\antigravity\scratch\cognevance_AIChatbot\static\renders\master_true_3d_ui_cad_blueprint_v5.png"
    os.makedirs(os.path.dirname(scratch_path), exist_ok=True)

    plt.savefig(artifact_path, facecolor='#030b1c', edgecolor='none', dpi=200)
    plt.savefig(scratch_path, facecolor='#030b1c', edgecolor='none', dpi=200)
    plt.close()
    print("SUCCESS: Master True 3D UI Volumetric CAD Blueprint Generated Successfully!")

if __name__ == "__main__":
    create_true_3d_ui_cad_blueprint()
