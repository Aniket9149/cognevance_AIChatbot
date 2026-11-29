"""
Master CAD Blueprint: True 3D Geodesic Armillary Quantum Sphere & UI Skeleton
Candidate: Aniket | QA & Architecture: Mr. Panda | Cognevance Technologies
Renders an exact, 100% replica of the Master Blueprint 1 with subdivided icosphere,
quarter cutaways, and 3D armillary gimbals.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os

def create_geodesic_icosphere(radius=240, subdivisions=3):
    # Base icosahedron golden ratio vertices
    phi = (1 + np.sqrt(5)) / 2
    verts = [
        [-1,  phi, 0], [ 1,  phi, 0], [-1, -phi, 0], [ 1, -phi, 0],
        [0, -1,  phi], [0,  1,  phi], [0, -1, -phi], [0,  1, -phi],
        [ phi, 0, -1], [ phi, 0,  1], [-phi, 0, -1], [-phi, 0,  1]
    ]
    verts = [v / np.linalg.norm(v) for v in verts]
    faces = [
        [0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11],
        [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8],
        [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9],
        [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]
    ]

    midpoint_cache = {}
    def get_midpoint(i1, i2):
        key = tuple(sorted((i1, i2)))
        if key in midpoint_cache:
            return midpoint_cache[key]
        m = (verts[i1] + verts[i2]) / 2.0
        m = m / np.linalg.norm(m)
        idx = len(verts)
        verts.append(m)
        midpoint_cache[key] = idx
        return idx

    for _ in range(subdivisions):
        new_faces = []
        for tri in faces:
            a, b, c = tri
            ab = get_midpoint(a, b)
            bc = get_midpoint(b, c)
            ca = get_midpoint(c, a)
            new_faces.extend([
                [a, ab, ca],
                [b, bc, ab],
                [c, ca, bc],
                [ab, bc, ca]
            ])
        faces = new_faces

    return np.array(verts) * radius, faces

def run():
    fig, ax = plt.subplots(figsize=(19.2, 10.8), dpi=200)
    fig.patch.set_facecolor('#04162e')
    ax.set_facecolor('#04162e')
    ax.set_xlim(0, 1920)
    ax.set_ylim(1080, 0)
    ax.axis('off')

    # Grid
    for x in range(0, 1921, 10):
        is_m = (x % 50 == 0)
        ax.plot([x, x], [0, 1080], color='#00f5ff' if is_m else '#0a2d58',
                lw=0.55 if is_m else 0.14, alpha=0.35 if is_m else 0.12, zorder=1)
    for y in range(0, 1081, 10):
        is_m = (y % 50 == 0)
        ax.plot([0, 1920], [y, y], color='#00f5ff' if is_m else '#0a2d58',
                lw=0.55 if is_m else 0.14, alpha=0.35 if is_m else 0.12, zorder=1)

    # Border & Ruler
    bm, im = 14, 22
    ax.plot([bm, 1920-bm, 1920-bm, bm, bm], [bm, bm, 1080-bm, 1080-bm, bm], color='#00f5ff', lw=1.8, zorder=2)
    ax.plot([im, 1920-im, 1920-im, im, im], [im, im, 1080-im, 1080-im, im], color='#00f5ff', lw=0.75, alpha=0.75, zorder=2)

    for x in range(bm, 1920 - bm + 1, 5):
        h = 5.5 if x % 50 == 0 else (3.5 if x % 10 == 0 else 1.8)
        ax.plot([x, x], [bm, bm + h], color='#00f5ff', lw=0.5, alpha=0.85)
        ax.plot([x, x], [1080 - bm, 1080 - bm - h], color='#00f5ff', lw=0.5, alpha=0.85)
    for y in range(bm, 1080 - bm + 1, 5):
        w = 5.5 if y % 50 == 0 else (3.5 if y % 10 == 0 else 1.8)
        ax.plot([bm, bm + w], [y, y], color='#00f5ff', lw=0.5, alpha=0.85)
        ax.plot([1920 - bm, 1920 - bm - w], [y, y], color='#00f5ff', lw=0.5, alpha=0.85)

    # Centerpiece Coordinates
    cx, cy = 940, 510

    # 3D Rotation Matrix (Yaw 28 deg, Pitch -22 deg, Roll 12 deg)
    yaw = np.radians(28)
    pitch = np.radians(-22)
    roll = np.radians(12)

    Ry = np.array([[np.cos(yaw), 0, np.sin(yaw)], [0, 1, 0], [-np.sin(yaw), 0, np.cos(yaw)]])
    Rx = np.array([[1, 0, 0], [0, np.cos(pitch), -np.sin(pitch)], [0, np.sin(pitch), np.cos(pitch)]])
    Rz = np.array([[np.cos(roll), -np.sin(roll), 0], [np.sin(roll), np.cos(roll), 0], [0, 0, 1]])
    R_mat = Rz @ Rx @ Ry

    # Generate Outer Geodesic Sphere (Subdivision Level 3 = 1,280 triangles)
    verts, faces = create_geodesic_icosphere(radius=240, subdivisions=3)
    r_verts = verts @ R_mat.T

    # Generate Inner Geodesic Core (Radius = 140)
    verts_in, faces_in = create_geodesic_icosphere(radius=140, subdivisions=2)
    r_verts_in = verts_in @ R_mat.T

    # Draw Inner Glowing Core Sphere
    for tri in faces_in:
        p1, p2, p3 = r_verts_in[tri]
        # Only visible front facing
        norm_z = (p1[2] + p2[2] + p3[2]) / 3
        if norm_z > -20:
            for pa, pb in [(p1, p2), (p2, p3), (p3, p1)]:
                ax.plot([cx + pa[0], cx + pb[0]], [cy - pa[1], cy - pb[1]],
                        color='#00f5ff', lw=0.45, alpha=0.6, zorder=5)

    # Draw Outer Sphere with 3D Quarter Cutaway (Upper Right Front Octant Cut Out)
    for tri in faces:
        p1, p2, p3 = r_verts[tri]
        # Check if triangle centroid is in the cutaway zone
        c_orig = (verts[tri[0]] + verts[tri[1]] + verts[tri[2]]) / 3
        # Cutout condition: x > 20 and y > 20 and z > 0
        if c_orig[0] > 15 and c_orig[1] > 15 and c_orig[2] > -20:
            continue # Cut out to reveal inner core!

        # Draw front-facing shell triangles
        norm_z = (p1[2] + p2[2] + p3[2]) / 3
        if norm_z > -40:
            # Depth alpha
            alpha = 0.35 + 0.55 * max(0, min(1, (norm_z + 40) / 280))
            for pa, pb in [(p1, p2), (p2, p3), (p3, p1)]:
                ax.plot([cx + pa[0], cx + pb[0]], [cy - pa[1], cy - pb[1]],
                        color='#ffffff' if norm_z > 140 else '#38bdf8', lw=0.38, alpha=alpha, zorder=6)

    # Cutaway Rim Edge Rings (Stepped Aperture Collar at Cutout)
    collar_t = np.linspace(0, 2*np.pi, 64)
    for cr_r in [140, 165, 195, 240]:
        c_pts = np.array([cr_r * np.cos(collar_t), cr_r * np.sin(collar_t), np.zeros_like(collar_t)]).T
        r_cpts = c_pts @ R_mat.T
        ax.plot(cx + r_cpts[:, 0], cy - r_cpts[:, 1], color='#00f5ff', lw=1.2, zorder=7)

    # 3D Dual-Rail Armillary Gimbal Rings in Perspective
    t_g = np.linspace(0, 2*np.pi, 180)
    # Ring 1: Equatorial Torus (R = 295)
    r1_rad = 295
    for dr in [-7, 7]:
        rg = r1_rad + dr
        pts = np.array([rg * np.cos(t_g), rg * np.sin(t_g), np.zeros_like(t_g)]).T
        # Tilt around X by 22 deg
        tilt_mat = np.array([[1, 0, 0], [0, np.cos(np.radians(22)), -np.sin(np.radians(22))], [0, np.sin(np.radians(22)), np.cos(np.radians(22))]])
        r_pts = (pts @ tilt_mat.T)
        ax.plot(cx + r_pts[:, 0], cy - r_pts[:, 1], color='#00f5ff', lw=1.8, zorder=8)
    for ga in range(0, 360, 15):
        garad = np.radians(ga)
        p_in = np.array([(r1_rad - 7) * np.cos(garad), (r1_rad - 7) * np.sin(garad), 0]) @ tilt_mat.T
        p_out = np.array([(r1_rad + 7) * np.cos(garad), (r1_rad + 7) * np.sin(garad), 0]) @ tilt_mat.T
        ax.plot([cx + p_in[0], cx + p_out[0]], [cy - p_in[1], cy - p_out[1]], color='#00f5ff', lw=0.9, zorder=8)

    # Ring 2: Polar Loop Torus (tilted 72 deg)
    r2_rad = 320
    for dr in [-7, 7]:
        rg = r2_rad + dr
        pts = np.array([np.zeros_like(t_g), rg * np.cos(t_g), rg * np.sin(t_g)]).T
        tilt2 = np.array([[np.cos(np.radians(28)), 0, np.sin(np.radians(28))], [0, 1, 0], [-np.sin(np.radians(28)), 0, np.cos(np.radians(28))]])
        r_pts = pts @ tilt2.T
        ax.plot(cx + r_pts[:, 0], cy - r_pts[:, 1], color='#38bdf8', lw=1.8, zorder=8)

    # Ring 3: Oblique Torus (tilted 45 deg)
    r3_rad = 345
    for dr in [-7, 7]:
        rg = r3_rad + dr
        pts = np.array([rg * np.cos(t_g), np.zeros_like(t_g), rg * np.sin(t_g)]).T
        tilt3 = np.array([[np.cos(np.radians(-42)), -np.sin(np.radians(-42)), 0], [np.sin(np.radians(-42)), np.cos(np.radians(-42)), 0], [0, 0, 1]])
        r_pts = pts @ tilt3.T
        ax.plot(cx + r_pts[:, 0], cy - r_pts[:, 1], color='#a855f7', lw=1.5, ls='--', zorder=8)

    # Mechanical Knuckle Axle Bosses
    for bx, by in [(cx + 295, cy + 5), (cx - 295, cy - 5), (cx + 150, cy - 280), (cx - 150, cy + 280)]:
        ax.add_patch(patches.Rectangle((bx - 12, by - 14), 24, 28, edgecolor='#00f5ff',
                                       facecolor='#062248', lw=1.4, zorder=10))
        ax.scatter(bx, by, color='#ffffff', s=35, zorder=11)

    # Polar Vernier Dial (R = 365, 388)
    dial_r1 = 365
    dial_r2 = 388
    ax.add_patch(plt.Circle((cx, cy), dial_r1, color='#00f5ff', fill=False, lw=1.2, zorder=4))
    ax.add_patch(plt.Circle((cx, cy), dial_r2, color='#00f5ff', fill=False, lw=0.75, ls='--', alpha=0.7, zorder=4))

    for deg in range(0, 360, 2):
        rad = np.radians(deg)
        is_m = (deg % 30 == 0)
        is_mid = (deg % 10 == 0)
        tlen = 14 if is_m else (8 if is_mid else 4)
        ax.plot([cx + (dial_r1 - tlen) * np.sin(rad), cx + dial_r1 * np.sin(rad)],
                [cy - (dial_r1 - tlen) * np.cos(rad), cy - dial_r1 * np.cos(rad)],
                color='#00f5ff', lw=0.9 if is_m else 0.4, alpha=0.85 if is_m else 0.5, zorder=4)
        if is_m:
            lbl_r = dial_r1 + 18
            ax.text(cx + lbl_r * np.sin(rad), cy - lbl_r * np.cos(rad), f"{deg:.2f}°",
                    color='#38bdf8', fontsize=6.5, family='monospace', weight='bold', ha='center', va='center')

    # Leader Callouts
    def cad_call(tx, ty, sx, sy, text):
        ax.annotate(text, xy=(tx, ty), xytext=(sx, sy),
                    arrowprops=dict(facecolor='#00f5ff', edgecolor='#00f5ff', arrowstyle='->', lw=1.0),
                    color='#00f5ff', fontsize=8.0, family='monospace', weight='bold')

    cad_call(cx + 65, cy - 25, cx + 240, cy - 390, "r = 24.000mm")
    cad_call(cx + 110, cy - 40, cx + 300, cy - 350, "r = 26.000mm")
    cad_call(cx + 250, cy - 60, cx + 330, cy - 305, "r = 36.000mm")
    cad_call(cx - 160, cy + 90, cx - 410, cy + 300, "r = 24.000mm")
    cad_call(cx - 290, cy + 110, cx - 430, cy + 350, "r = 34.000mm")
    cad_call(cx - 180, cy + 180, cx - 360, cy + 400, "r = 36.000mm")
    ax.text(cx + 260, cy + 160, "±0.002mm", color='#00f5ff', fontsize=8.0, family='monospace', weight='bold')

    # =========================================================================
    # LEFT PANEL
    # =========================================================================
    lp_x = 36
    lp_w = 420

    # Material Register
    b1_y = 36
    b1_h = 360
    ax.add_patch(patches.Rectangle((lp_x, b1_y), lp_w, b1_h, edgecolor='#00f5ff', facecolor='#030f24', lw=1.4, alpha=0.92))
    ax.text(lp_x + 14, b1_y + 24, "MATERIAL SPECIFICATION REGISTER", color='#00f5ff', fontsize=9.0, weight='bold', family='monospace')
    ax.plot([lp_x, lp_x + lp_w], [b1_y + 36, b1_y + 36], color='#00f5ff', lw=1.0)

    ax.text(lp_x + 12, b1_y + 55, "ID", color='#94a3b8', fontsize=7.2, weight='bold', family='monospace')
    ax.text(lp_x + 65, b1_y + 55, "Refractive\nIndex", color='#94a3b8', fontsize=7.0, weight='bold', family='monospace')
    ax.text(lp_x + 155, b1_y + 55, "Transmission\nCoeff.", color='#94a3b8', fontsize=7.0, weight='bold', family='monospace')
    ax.text(lp_x + 258, b1_y + 55, "PBR Maps", color='#94a3b8', fontsize=7.0, weight='bold', family='monospace')
    ax.text(lp_x + 350, b1_y + 55, "Density", color='#94a3b8', fontsize=7.0, weight='bold', family='monospace')
    ax.plot([lp_x + 8, lp_x + lp_w - 8], [b1_y + 75, b1_y + 75], color='#0e3a6a', lw=0.8)

    mat_rows = [
        ("MAT-01", "1.200", "0.01", "0.80", "1.40"),
        ("MAT-02", "1.350", "0.02", "0.83", "0.50"),
        ("MAT-03", "1.300", "0.03", "0.95", "0.60"),
        ("MAT-04", "1.200", "0.03", "0.90", "1.30"),
        ("MAT-05", "1.300", "0.04", "0.90", "0.60"),
        ("MAT-06", "1.200", "0.04", "0.90", "0.10"),
        ("MAT-07", "1.300", "0.05", "0.90", "0.60"),
        ("MAT-08", "1.800", "0.06", "0.90", "0.60")
    ]
    for mi, (mid, mr, mt, mp, md) in enumerate(mat_rows):
        my = b1_y + 98 + mi * 30
        ax.text(lp_x + 12, my, mid, color='#00f5ff', fontsize=7.5, family='monospace', weight='bold')
        ax.text(lp_x + 75, my, mr, color='#ffffff', fontsize=7.5, family='monospace')
        ax.text(lp_x + 160, my, mt, color='#38bdf8', fontsize=7.5, family='monospace')
        ax.text(lp_x + 205, my, mp, color='#cbd5e1', fontsize=7.5, family='monospace')
        sw_box = patches.Rectangle((lp_x + 270, my - 12), 36, 16, edgecolor='#00f5ff',
                                   facecolor='#0a3260' if mi % 2 == 0 else '#0e4278', lw=0.8)
        ax.add_patch(sw_box)
        ax.text(lp_x + 355, my, md, color='#e2e8f0', fontsize=7.5, family='monospace')
        ax.plot([lp_x + 8, lp_x + lp_w - 8], [my + 8, my + 8], color='#072242', lw=0.5)

    # Resonance Waveform
    b2_y = 415
    b2_h = 160
    ax.add_patch(patches.Rectangle((lp_x, b2_y), lp_w, b2_h, edgecolor='#00f5ff', facecolor='#030f24', lw=1.4, alpha=0.92))
    ax.text(lp_x + lp_w - 120, b2_y + 22, "Resonance Frequency\nResponse", color='#38bdf8', fontsize=6.5, family='monospace', ha='center')
    t_wave = np.linspace(0, 12 * np.pi, 300)
    wave_decay = np.exp(-0.08 * t_wave) * np.sin(t_wave)
    wx = lp_x + 20 + (t_wave / (12 * np.pi)) * (lp_w - 40)
    wy = b2_y + 90 - wave_decay * 55
    ax.plot(wx, wy, color='#00f5ff', lw=1.4)
    ax.plot([lp_x + 20, lp_x + lp_w - 20], [b2_y + 90, b2_y + 90], color='#0e3a6a', lw=0.6, ls=':')

    # Euler Matrix Box
    b3_y = 595
    b3_h = 165
    ax.add_patch(patches.Rectangle((lp_x, b3_y), lp_w, b3_h, edgecolor='#00f5ff', facecolor='#030f24', lw=1.4, alpha=0.92))
    euler_txt = [
        "Euler = |  1    0.707   0   |",
        "        | -0.88 -0.00   0   |",
        "        |  0    0.707   1   |"
    ]
    for ei, el in enumerate(euler_txt):
        ax.text(lp_x + 14, b3_y + 40 + ei * 20, el, color='#00f5ff', fontsize=7.8, family='monospace', weight='bold')

    r_theta_txt = [
        "R(theta) = |  0   -sin(theta)  cos(theta) |",
        "           | -sin(theta)  cos(theta)    0    |",
        "           |  0         0          1    |"
    ]
    for ri, rl in enumerate(r_theta_txt):
        ax.text(lp_x + 200, b3_y + 40 + ri * 20, rl, color='#38bdf8', fontsize=7.5, family='monospace')

    # Fibonacci Lattice Spiral Box
    b4_y = 780
    b4_h = 160
    ax.add_patch(patches.Rectangle((lp_x, b4_y), lp_w, b4_h, edgecolor='#00f5ff', facecolor='#030f24', lw=1.4, alpha=0.92))
    sp_box_x = lp_x + 15
    sp_box_y = b4_y + 15
    sp_box_s = 130
    ax.add_patch(patches.Rectangle((sp_box_x, sp_box_y), sp_box_s, sp_box_s, edgecolor='#00f5ff', facecolor='#051a36', lw=0.8))

    fib_theta = np.linspace(0, 4.5 * np.pi, 200)
    fib_r = 2.0 * np.exp(0.18 * fib_theta)
    fib_x = sp_box_x + sp_box_s/2 + fib_r * np.cos(fib_theta) * 0.45
    fib_y = sp_box_y + sp_box_s/2 + fib_r * np.sin(fib_theta) * 0.45
    ax.plot(fib_x, fib_y, color='#00f5ff', lw=1.2)

    ax.text(lp_x + 165, b4_y + 45, "Fibonacci lattice\nspiral distribution:", color='#ffffff', fontsize=8.5, weight='bold', family='monospace')
    ax.text(lp_x + 165, b4_y + 95, "Algorithm = [ pi * n ] / [ 2*(n+1) ]", color='#00f5ff', fontsize=7.8, family='monospace')
    ax.text(lp_x + 165, b4_y + 125, "Golden Angle: 137.5077°", color='#38bdf8', fontsize=7.5, family='monospace')

    # =========================================================================
    # RIGHT PANEL (TOP, FRONT, SIDE Orthographic 3-Views)
    # =========================================================================
    rp_x = 1424
    rp_w = 460
    ax.add_patch(patches.Rectangle((rp_x, 36), rp_w, 724, edgecolor='#00f5ff', facecolor='#030f24', lw=1.4, alpha=0.92))

    # Row 1: TOP
    r1_cy = 150
    c_top_x = rp_x + 110
    for tr in [25, 45, 68]:
        ax.add_patch(plt.Circle((c_top_x, r1_cy), tr, color='#00f5ff', fill=False, lw=1.0))
    ax.plot([c_top_x - 80, c_top_x + 80], [r1_cy, r1_cy], color='#38bdf8', lw=0.6, ls='-.')
    ax.plot([c_top_x, c_top_x], [r1_cy - 80, r1_cy + 80], color='#38bdf8', lw=0.6, ls='-.')
    ax.text(c_top_x, r1_cy + 85, "TOP", color='#ffffff', fontsize=8.0, weight='bold', family='monospace', ha='center')

    axon_x = rp_x + 320
    ax.add_patch(plt.Circle((axon_x, r1_cy), 55, color='#00f5ff', fill=False, lw=1.2))
    ax.plot([axon_x, axon_x + 55], [r1_cy, r1_cy], color='#00f5ff', lw=1.4)
    ax.plot([axon_x, axon_x], [r1_cy, r1_cy - 55], color='#00f5ff', lw=1.4)
    ax.add_patch(plt.Circle((axon_x, r1_cy), 32, color='#38bdf8', fill=False, lw=1.0, ls='--'))
    ax.add_patch(plt.Circle((axon_x, r1_cy), 16, color='#a855f7', fill=False, lw=1.0))
    ax.text(axon_x, r1_cy - 68, "45°", color='#38bdf8', fontsize=7.5, family='monospace', ha='center')
    ax.plot([rp_x, rp_x + rp_w], [260, 260], color='#00f5ff', lw=0.8)

    # Row 2: FRONT
    r2_cy = 380
    c_front_x = rp_x + 110
    for fr in [25, 45, 68]:
        ax.add_patch(plt.Circle((c_front_x, r2_cy), fr, color='#00f5ff', fill=False, lw=1.0))
    ax.plot([c_front_x - 75, c_front_x + 75], [r2_cy - 8, r2_cy - 8], color='#00f5ff', lw=1.2)
    ax.plot([c_front_x - 75, c_front_x + 75], [r2_cy + 8, r2_cy + 8], color='#00f5ff', lw=1.2)
    ax.text(c_front_x, r2_cy + 85, "FRONT", color='#ffffff', fontsize=8.0, weight='bold', family='monospace', ha='center')

    axon2_x = rp_x + 320
    ax.add_patch(plt.Circle((axon2_x, r2_cy), 55, color='#00f5ff', fill=False, lw=1.2))
    ax.add_patch(patches.Rectangle((axon2_x - 12, r2_cy - 65), 24, 130, edgecolor='#00f5ff', facecolor='#062046', lw=1.2))
    ax.text(axon2_x, r2_cy + 85, "SIDE", color='#ffffff', fontsize=8.0, weight='bold', family='monospace', ha='center')
    ax.plot([rp_x, rp_x + rp_w], [490, 490], color='#00f5ff', lw=0.8)

    # Row 3: SIDE SECTION
    r3_cy = 610
    c_side_x = rp_x + 110
    ax.add_patch(plt.Circle((c_side_x, r3_cy), 65, color='#00f5ff', fill=False, lw=1.4))
    for h_off in range(-60, 61, 8):
        half_len = np.sqrt(max(0, 65**2 - h_off**2))
        ax.plot([c_side_x + h_off, c_side_x + h_off], [r3_cy - half_len, r3_cy + half_len], color='#00f5ff', lw=0.5, alpha=0.6)

    axon3_x = rp_x + 320
    ax.add_patch(plt.Circle((axon3_x, r3_cy), 65, color='#00f5ff', fill=False, lw=1.2))
    for gx in range(-50, 51, 15):
        gh = np.sqrt(max(0, 65**2 - gx**2))
        ax.plot([axon3_x + gx, axon3_x + gx], [r3_cy - gh, r3_cy + gh], color='#38bdf8', lw=0.45, alpha=0.5)
    ax.text(axon3_x, r3_cy - 75, "145°", color='#38bdf8', fontsize=7.5, family='monospace', ha='center')

    # =========================================================================
    # MASTER TITLE BLOCK (BOTTOM-RIGHT)
    # =========================================================================
    tb_y = 780
    tb_h = 248
    ax.add_patch(patches.Rectangle((rp_x, tb_y), rp_w, tb_h, edgecolor='#00f5ff', facecolor='#030f24', lw=2.0))

    ax.plot([rp_x, rp_x + rp_w], [tb_y + 24, tb_y + 24], color='#00f5ff', lw=0.8)
    ax.plot([rp_x, rp_x + rp_w], [tb_y + 44, tb_y + 44], color='#00f5ff', lw=0.8)
    ax.plot([rp_x, rp_x + rp_w], [tb_y + 64, tb_y + 64], color='#00f5ff', lw=0.8)
    ax.plot([rp_x, rp_x + rp_w], [tb_y + 84, tb_y + 84], color='#00f5ff', lw=1.2)

    ax.plot([rp_x + 50, rp_x + 50], [tb_y, tb_y + 84], color='#00f5ff', lw=0.8)
    ax.plot([rp_x + 130, rp_x + 130], [tb_y, tb_y + 84], color='#00f5ff', lw=0.8)
    ax.plot([rp_x + 360, rp_x + 360], [tb_y, tb_y + 84], color='#00f5ff', lw=0.8)

    rev_data = [
        ("01", "10/26", "INITIAL RELEASE", "Non"),
        ("02", "10/28", "GEOMETRIC REFINEMENT", "Rehm"),
        ("03", "11/30", "MASTER 3D CAD FINAL", "Asfom")
    ]
    for r_i, (rv, rdate, rdesc, rsign) in enumerate(rev_data):
        ry_v = tb_y + 16 + r_i * 20
        ax.text(rp_x + 25, ry_v, rv, color='#00f5ff', fontsize=7.2, family='monospace', ha='center')
        ax.text(rp_x + 90, ry_v, rdate, color='#ffffff', fontsize=7.0, family='monospace', ha='center')
        ax.text(rp_x + 145, ry_v, rdesc, color='#cbd5e1', fontsize=7.0, family='monospace')
        ax.text(rp_x + 400, ry_v, rsign, color='#94a3b8', fontsize=7.0, family='monospace', ha='center')

    ax.text(rp_x + 25, tb_y + 78, "Rev", color='#94a3b8', fontsize=6.5, family='monospace', ha='center')
    ax.text(rp_x + 90, tb_y + 78, "DATE", color='#94a3b8', fontsize=6.5, family='monospace', ha='center')
    ax.text(rp_x + 245, tb_y + 78, "Revision Description", color='#94a3b8', fontsize=6.5, family='monospace', ha='center')
    ax.text(rp_x + 400, tb_y + 78, "STATUS", color='#94a3b8', fontsize=6.5, family='monospace', ha='center')

    ax.text(rp_x + rp_w/2, tb_y + 115, "SYSTEM BLUEPRINT: 3D ULTRA-DENSE QUANTUM NEURAL",
            color='#ffffff', fontsize=8.5, weight='bold', family='monospace', ha='center')
    ax.text(rp_x + rp_w/2, tb_y + 135, "SPHERE & UI SKELETON V5.0 (360K MESH RESOLUTION)",
            color='#ffffff', fontsize=8.5, weight='bold', family='monospace', ha='center')
    ax.text(rp_x + rp_w/2, tb_y + 155, "- CANDIDATE: ANIKET | QA: MR. PANDA",
            color='#00f5ff', fontsize=8.0, weight='bold', family='monospace', ha='center')

    ax.plot([rp_x, rp_x + rp_w], [tb_y + 175, tb_y + 175], color='#00f5ff', lw=1.2)
    ax.plot([rp_x + 230, rp_x + 230], [tb_y + 175, tb_y + tb_h], color='#00f5ff', lw=1.2)

    # ANSI 3rd Angle Cone
    sym_x, sym_y = rp_x + 115, tb_y + 210
    ax.plot([sym_x - 22, sym_x + 10], [sym_y - 12, sym_y - 6], color='#00f5ff', lw=1.0)
    ax.plot([sym_x - 22, sym_x + 10], [sym_y + 12, sym_y + 6], color='#00f5ff', lw=1.0)
    ax.plot([sym_x - 22, sym_x - 22], [sym_y - 12, sym_y + 12], color='#00f5ff', lw=1.0)
    ax.plot([sym_x + 10, sym_x + 10], [sym_y - 6, sym_y + 6], color='#00f5ff', lw=1.0)
    ax.add_patch(plt.Circle((sym_x + 36, sym_y), 6, color='#00f5ff', fill=False, lw=1.0))
    ax.add_patch(plt.Circle((sym_x + 36, sym_y), 12, color='#00f5ff', fill=False, lw=1.0))
    ax.plot([sym_x - 30, sym_x + 56], [sym_y, sym_y], color='#38bdf8', lw=0.6, ls='-.')

    # Scale Bar
    sc_x = rp_x + 260
    sc_y = tb_y + 210
    ax.plot([sc_x, sc_x + 160], [sc_y, sc_y], color='#00f5ff', lw=1.2)
    for si, smm in enumerate([0, 10, 20, 30, 50]):
        spx = sc_x + si * 40
        ax.plot([spx, spx], [sc_y - 6, sc_y + 6], color='#00f5ff', lw=1.0)
        ax.text(spx, sc_y - 10, f"{smm}", color='#94a3b8', fontsize=6.5, family='monospace', ha='center')
    ax.text(sc_x + 80, sc_y + 18, "SCALE: 1:1 METRIC (mm)", color='#38bdf8', fontsize=7.0, family='monospace', ha='center')

    # 3D Triad
    triad_x, triad_y = rp_x + 60, tb_y - 30
    ax.annotate('', xy=(triad_x + 35, triad_y), xytext=(triad_x, triad_y), arrowprops=dict(arrowstyle='->', color='#00f5ff', lw=1.5))
    ax.text(triad_x + 42, triad_y, "X", color='#00f5ff', fontsize=7.5, family='monospace', weight='bold')
    ax.annotate('', xy=(triad_x, triad_y - 35), xytext=(triad_x, triad_y), arrowprops=dict(arrowstyle='->', color='#38bdf8', lw=1.5))
    ax.text(triad_x, triad_y - 42, "Z", color='#38bdf8', fontsize=7.5, family='monospace', weight='bold', ha='center')
    ax.annotate('', xy=(triad_x - 22, triad_y + 22), xytext=(triad_x, triad_y), arrowprops=dict(arrowstyle='->', color='#a855f7', lw=1.5))
    ax.text(triad_x - 30, triad_y + 26, "Y", color='#a855f7', fontsize=7.5, family='monospace', weight='bold')

    # Save
    plt.tight_layout(pad=0)
    artifact_path = r"C:\Users\as712\.gemini\antigravity\brain\947f355e-0e8c-4e72-b919-511478da5766\perfect_autocad_3d_armillary_blueprint_v5.png"
    scratch_path = r"C:\Users\as712\.gemini\antigravity\scratch\cognevance_AIChatbot\static\renders\perfect_autocad_3d_armillary_blueprint_v5.png"
    os.makedirs(os.path.dirname(scratch_path), exist_ok=True)

    plt.savefig(artifact_path, facecolor='#04162e', edgecolor='none', dpi=200)
    plt.savefig(scratch_path, facecolor='#04162e', edgecolor='none', dpi=200)
    plt.close()
    print("SUCCESS: Perfect AutoCAD 3D Armillary Master Blueprint Generated!")

if __name__ == "__main__":
    run()
