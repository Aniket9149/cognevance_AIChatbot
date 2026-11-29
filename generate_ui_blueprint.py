"""
Master CAD Blueprint Generator: 3D Cinematic UI Skeleton & Structural Pillars V3.0
Candidate: Aniket | QA & Architecture: Mr. Panda
Generates high-resolution 4K/1080p architectural blueprint diagram.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os

def generate_ui_blueprint():
    # 16:9 Canvas (1920x1080 coordinate space)
    fig, ax = plt.subplots(figsize=(19.2, 10.8), dpi=150)
    fig.patch.set_facecolor('#051329')
    ax.set_facecolor('#051329')
    ax.set_xlim(0, 1920)
    ax.set_ylim(0, 1080)
    ax.invert_yaxis() # Top-down screen coordinates (0,0 is top-left)

    # 1. Technical CAD Background Grid
    for x in range(0, 1920, 20):
        alpha = 0.12 if x % 100 == 0 else 0.04
        lw = 0.8 if x % 100 == 0 else 0.4
        ax.axvline(x, color='#00f5ff', alpha=alpha, linewidth=lw)
    for y in range(0, 1080, 20):
        alpha = 0.12 if y % 100 == 0 else 0.04
        lw = 0.8 if y % 100 == 0 else 0.4
        ax.axhline(y, color='#00f5ff', alpha=alpha, linewidth=lw)

    # CAD Border Calipers with Millimeter Ticks
    ax.plot([0, 1920, 1920, 0, 0], [0, 0, 1080, 1080, 0], color='#00f5ff', linewidth=1.5, alpha=0.8)
    for x in range(0, 1920, 10):
        h = 8 if x % 50 == 0 else (5 if x % 10 == 0 else 2)
        ax.plot([x, x], [0, h], color='#00f5ff', linewidth=0.6, alpha=0.6)
        ax.plot([x, x], [1080, 1080 - h], color='#00f5ff', linewidth=0.6, alpha=0.6)
    for y in range(0, 1080, 10):
        w = 8 if y % 50 == 0 else (5 if y % 10 == 0 else 2)
        ax.plot([0, w], [y, y], color='#00f5ff', linewidth=0.6, alpha=0.6)
        ax.plot([1920, 1920 - w], [y, y], color='#00f5ff', linewidth=0.6, alpha=0.6)

    # Helper: Dimension Leader Line
    def add_dim(x1, y1, x2, y2, text, offset=15, is_vertical=False):
        color = '#ffffff'
        if is_vertical:
            ax.annotate('', xy=(x1, y1), xytext=(x1, y2),
                        arrowprops=dict(arrowstyle='<->', color=color, lw=0.9))
            ax.text(x1 + offset, (y1 + y2) / 2, text, color=color, fontsize=8,
                    family='monospace', va='center', rotation=-90)
        else:
            ax.annotate('', xy=(x1, y1), xytext=(x2, y1),
                        arrowprops=dict(arrowstyle='<->', color=color, lw=0.9))
            ax.text((x1 + x2) / 2, y1 - offset, text, color=color, fontsize=8,
                    family='monospace', ha='center', va='bottom')

    # -------------------------------------------------------------------------
    # PILLAR 2: TOP COMMAND DECK
    # -------------------------------------------------------------------------
    # Header Outer Bounding Frame
    top_deck = patches.Rectangle((26, 20), 1868, 64, linewidth=1.2, edgecolor='#00f5ff',
                                 facecolor='#082042', alpha=0.65, linestyle='--')
    ax.add_patch(top_deck)
    add_dim(26, 12, 1894, 12, 'VIEWPORT COMMAND DECK: calc(100vw - 52px) [1868px]')
    add_dim(18, 20, 18, 84, '64px', is_vertical=True)

    # Title Block Container (Left)
    title_box = patches.FancyBboxPatch((36, 26), 380, 52, boxstyle="round,pad=2",
                                       edgecolor='#00f5ff', facecolor='#051a36', linewidth=1.5, alpha=0.9)
    ax.add_patch(title_box)
    ax.text(48, 46, "[#] CAD WIREFRAME BLUEPRINT: QUANTUM NEURAL CORE", color='#00f5ff',
            fontsize=9.5, weight='bold', family='monospace')
    ax.text(48, 64, "DRAWING NO: QNC-V3.0 | 360K RESOLUTION MESH SCHEMATIC", color='#94a3b8',
            fontsize=7.5, family='monospace')
    add_dim(36, 90, 416, 90, 'Title Block: 380px', offset=-14)

    # Telemetry Specs Deck (Right)
    spec_titles = [("VELOCITY (v)", "12.4 m/s", "#38bdf8"),
                   ("ACCELERATION (a)", "-4.2 m/s²", "#ec4899"),
                   ("MOTION KINEMATICS", "DHO + EULER-LAGRANGE", "#00f5ff"),
                   ("PBR SHADERS", "7-LAYER PBR", "#a855f7"),
                   ("RENDER ENGINE", "[EXPORT]", "#ffffff")]
    start_x = 1894 - (5 * 105 + 4 * 8)
    for i, (k, v, c) in enumerate(spec_titles):
        bx = start_x + i * 113
        cell = patches.FancyBboxPatch((bx, 26), 105, 52, boxstyle="round,pad=2",
                                      edgecolor='#00f5ff' if i < 4 else '#38bdf8',
                                      facecolor='#0a2852' if i == 4 else '#051a36',
                                      linewidth=1.0, alpha=0.85)
        ax.add_patch(cell)
        ax.text(bx + 52, 42, k, color='#64748b', fontsize=6.2, family='monospace', ha='center')
        ax.text(bx + 52, 62, v, color=c, fontsize=7.8, weight='bold', family='monospace', ha='center')

    # -------------------------------------------------------------------------
    # PILLAR 3: SPATIAL 3D CORE ARENA
    # -------------------------------------------------------------------------
    center_x = 730
    center_y = 540
    # Dashed Interaction Circles
    r_outer = 380
    c_outer = plt.Circle((center_x, center_y), r_outer, color='#00f5ff', fill=False,
                         linestyle=':', linewidth=1.2, alpha=0.55)
    c_mid = plt.Circle((center_x, center_y), 240, color='#38bdf8', fill=False,
                       linestyle='--', linewidth=1.0, alpha=0.45)
    c_inner = plt.Circle((center_x, center_y), 120, color='#a855f7', fill=False,
                         linestyle='-', linewidth=1.5, alpha=0.6)
    c_nuc = plt.Circle((center_x, center_y), 30, color='#ffffff', fill=True, alpha=0.9)
    ax.add_patch(c_outer)
    ax.add_patch(c_mid)
    ax.add_patch(c_inner)
    ax.add_patch(c_nuc)

    # Raycast Lines
    for angle in [30, 75, 120, 165, 210, 255, 300, 345]:
        rad = np.radians(angle)
        x2 = center_x + np.cos(rad) * r_outer
        y2 = center_y + np.sin(rad) * r_outer
        ax.plot([center_x, x2], [center_y, y2], color='#00f5ff', linewidth=0.6, alpha=0.25, linestyle='--')

    ax.text(center_x, center_y - r_outer - 15, "PILLAR 3: SPATIAL 3D CORE ARENA", color='#00f5ff',
            fontsize=10, weight='bold', family='monospace', ha='center')
    ax.text(center_x, center_y - r_outer - 3, "Visual Anchor: (X: 38% [730px], Y: 50% [540px]) | R = 420px Unobstructed Raycast Target",
            color='#94a3b8', fontsize=7.5, family='monospace', ha='center')

    # Ray Collision Vector Indicator
    ax.annotate('Cursor Collision Ray Vector (v = 12.4 m/s)', xy=(center_x + 180, center_y - 180),
                xytext=(center_x + 280, center_y - 280),
                arrowprops=dict(facecolor='#a855f7', edgecolor='#ffffff', arrowstyle='->', lw=1.5),
                color='#a855f7', fontsize=8, family='monospace', weight='bold')

    # -------------------------------------------------------------------------
    # PILLAR 4: RIGHT WING FLIGHT DECK (STATIONARY CHAT TERMINAL)
    # -------------------------------------------------------------------------
    term_x = 1474
    term_y = 104
    term_w = 420
    term_h = 950 # 1080 - 104 - 26
    terminal = patches.FancyBboxPatch((term_x, term_y), term_w, term_h, boxstyle="round,pad=4",
                                      edgecolor='#00f5ff', facecolor='#051329', linewidth=1.8, alpha=0.92)
    ax.add_patch(terminal)
    add_dim(term_x + term_w + 14, term_y, term_x + term_w + 14, term_y + term_h,
            'calc(100vh - 130px) [950px]', is_vertical=True, offset=12)

    # Flight Deck Segment 1: Header (46px)
    term_head = patches.Rectangle((term_x, term_y), term_w, 46, edgecolor='#00f5ff',
                                  facecolor='#081c3c', linewidth=1.0, alpha=0.8)
    ax.add_patch(term_head)
    ax.text(term_x + 16, term_y + 28, "[SYS] CAD CONVERSATION FLIGHT DECK (W: 420px)", color='#00f5ff',
            fontsize=8.2, weight='bold', family='monospace')
    ax.text(term_x + term_w - 65, term_y + 28, "● ONLINE", color='#10b981',
            fontsize=8, weight='bold', family='monospace')
    ax.text(term_x + term_w - 120, term_y + 14, "H: 46px", color='#94a3b8', fontsize=6.5, family='monospace')

    # Flight Deck Segment 2: Stream Box (Flex 1)
    stream_y = term_y + 46
    stream_h = term_h - 46 - 44 - 52
    stream_box = patches.Rectangle((term_x, stream_y), term_w, stream_h, edgecolor='none',
                                   facecolor='#030a18', alpha=0.5)
    ax.add_patch(stream_box)
    ax.text(term_x + term_w - 120, stream_y + 16, f"Stream: {stream_h}px", color='#64748b', fontsize=6.5, family='monospace')

    # Simulated Messages inside Stream
    bot_msg = patches.FancyBboxPatch((term_x + 14, stream_y + 30), 390, 70, boxstyle="round,pad=2",
                                     edgecolor='#00f5ff', facecolor='#081c3c', linewidth=0.8, alpha=0.7)
    ax.add_patch(bot_msg)
    ax.text(term_x + 24, stream_y + 50, "[SYSTEM INIT] Pure Blueprint Wireframe Rendering Mode Active.",
            color='#38bdf8', fontsize=7, family='monospace')
    ax.text(term_x + 24, stream_y + 68, "Inspecting 3D structural shapes, vertex lattices, and gimbal vector",
            color='#cbd5e1', fontsize=6.8, family='monospace')
    ax.text(term_x + 24, stream_y + 84, "geometry line by line. All 4 cores separated with 6mm airgaps.",
            color='#cbd5e1', fontsize=6.8, family='monospace')

    user_msg = patches.FancyBboxPatch((term_x + 110, stream_y + 115), 294, 34, boxstyle="round,pad=2",
                                      edgecolor='#00f5ff', facecolor='#0284c7', linewidth=1.0, alpha=0.55)
    ax.add_patch(user_msg)
    ax.text(term_x + 120, stream_y + 136, "Explain the UI load-bearing pillars", color='#ffffff',
            fontsize=7, family='monospace')

    bot_msg2 = patches.FancyBboxPatch((term_x + 14, stream_y + 165), 390, 52, boxstyle="round,pad=2",
                                      edgecolor='#00f5ff', facecolor='#081c3c', linewidth=0.8, alpha=0.7)
    ax.add_patch(bot_msg2)
    ax.text(term_x + 24, stream_y + 185, "[ARCHITECTURE] 6 Structural load-bearing pillars erected.",
            color='#38bdf8', fontsize=7, family='monospace')
    ax.text(term_x + 24, stream_y + 203, "Stationary flight deck locked at Right: 26px with zero tilt.",
            color='#cbd5e1', fontsize=6.8, family='monospace')

    # Flight Deck Segment 3: Chips Tray (44px)
    chips_y = stream_y + stream_h
    chips_bar = patches.Rectangle((term_x, chips_y), term_w, 44, edgecolor='#00f5ff',
                                  facecolor='#051329', linewidth=0.8, alpha=0.8)
    ax.add_patch(chips_bar)
    chips = ["What is NLP?", "Recommendations", "Project Info", "Mr. Panda"]
    for ci, ct in enumerate(chips):
        cx = term_x + 12 + ci * 98
        chip_patch = patches.FancyBboxPatch((cx, chips_y + 8), 90, 26, boxstyle="round,pad=2",
                                           edgecolor='#00f5ff', facecolor='#082042', linewidth=0.8, alpha=0.8)
        ax.add_patch(chip_patch)
        ax.text(cx + 45, chips_y + 24, ct, color='#bae6fd', fontsize=6.5, family='monospace', ha='center')

    # Flight Deck Segment 4: Input Row (52px)
    input_y = chips_y + 44
    input_bar = patches.Rectangle((term_x, input_y), term_w, 52, edgecolor='#00f5ff',
                                  facecolor='#081c3c', linewidth=1.0, alpha=0.95)
    ax.add_patch(input_bar)
    input_box = patches.FancyBboxPatch((term_x + 12, input_y + 10), 290, 32, boxstyle="round,pad=2",
                                       edgecolor='#00f5ff', facecolor='#030a18', linewidth=0.8)
    ax.add_patch(input_box)
    ax.text(term_x + 22, input_y + 29, "Enter inquiry to test NLP inference...", color='#64748b',
            fontsize=7, family='monospace')
    exec_btn = patches.FancyBboxPatch((term_x + 312, input_y + 10), 96, 32, boxstyle="round,pad=2",
                                      edgecolor='#00f5ff', facecolor='#00f5ff', linewidth=0.8)
    ax.add_patch(exec_btn)
    ax.text(term_x + 360, input_y + 29, "EXECUTE", color='#051329', fontsize=8, weight='bold',
            family='monospace', ha='center')

    # -------------------------------------------------------------------------
    # PILLAR 5: BOTTOM-LEFT TELEMETRY & AUDIO FFT DOCK
    # -------------------------------------------------------------------------
    dock_x = 26
    dock_y = 860
    dock_w = 540
    dock_h = 194 # 1080 - 860 - 26
    dock_box = patches.FancyBboxPatch((dock_x, dock_y), dock_w, dock_h, boxstyle="round,pad=3",
                                      edgecolor='#00f5ff', facecolor='#051329', linewidth=1.5, alpha=0.9)
    ax.add_patch(dock_box)
    add_dim(dock_x, dock_y - 12, dock_x + dock_w, dock_y - 12, 'Pillar 5 Telemetry Dock: 540px')
    add_dim(dock_x + dock_w + 14, dock_y, dock_x + dock_w + 14, dock_y + dock_h,
            '194px', is_vertical=True, offset=12)

    # FFT Header
    ax.text(dock_x + 14, dock_y + 18, "AUDIO / NLP KINETIC WAVEFORM FFT SPECTRUM", color='#00f5ff',
            fontsize=8, weight='bold', family='monospace')
    ax.text(dock_x + dock_w - 70, dock_y + 18, "[IDLE]", color='#10b981',
            fontsize=8, family='monospace')

    # FFT Waveform Simulation Canvas (480px x 34px)
    fft_box = patches.Rectangle((dock_x + 14, dock_y + 26), 512, 36, edgecolor='#00f5ff',
                                facecolor='#030a18', linewidth=0.8, alpha=0.9)
    ax.add_patch(fft_box)
    for bi in range(48):
        bh = 6 + 18 * np.sin(bi * 0.22) * np.cos(bi * 0.12)
        bh = max(3, min(30, abs(bh)))
        bar_patch = patches.Rectangle((dock_x + 18 + bi * 10.5, dock_y + 26 + 36 - bh), 8, bh,
                                      facecolor='#00f5ff' if bi < 28 else '#a855f7', alpha=0.85)
        ax.add_patch(bar_patch)

    # Specification Register Lines
    specs = [
        ("MAT-01:", "Stepped Aperture Collar & 4 Concentric Core Rings (Coaxial Separation)"),
        ("MAT-02:", "360° Radial Cursor Collision Flux Vector Field (Cyan-Violet Gradient)"),
        ("MAT-03:", "Thick Dual-Rail Gimbal Orbits with Mechanical Cylindrical Axle Bosses"),
        ("MAT-04:", "Inverse-Square Spatial Flux Ripples & Fibonacci 6,400 Particle Lattice")
    ]
    for si, (mk, mv) in enumerate(specs):
        sy = dock_y + 78 + si * 18
        ax.text(dock_x + 14, sy, mk, color='#00f5ff', fontsize=7.2, weight='bold', family='monospace')
        ax.text(dock_x + 72, sy, mv, color='#cbd5e1', fontsize=7.0, family='monospace')

    ax.text(dock_x + 14, dock_y + 168, "Candidate: Aniket | QA & Architecture: Mr. Panda",
            color='#94a3b8', fontsize=7.2, family='monospace')

    # -------------------------------------------------------------------------
    # STRUCTURAL INSET: Z-INDEX DEPTH STACKING DIAGRAM
    # -------------------------------------------------------------------------
    inset_x = 600
    inset_y = 860
    inset_w = 420
    inset_h = 194
    inset_box = patches.FancyBboxPatch((inset_x, inset_y), inset_w, inset_h, boxstyle="round,pad=2",
                                       edgecolor='#38bdf8', facecolor='#051a36', linewidth=1.0, alpha=0.85)
    ax.add_patch(inset_box)
    ax.text(inset_x + 12, inset_y + 18, "DEPTH STACKING HARNESS (Z-PLANE MATRIX)", color='#38bdf8',
            fontsize=8, weight='bold', family='monospace')

    depth_layers = [
        ("Z: 0", "Base Viewport Canvas Container (100vw x 100vh)"),
        ("Z: 1", "WebGL 3D Core Arena (Three.js WebGLRenderer)"),
        ("Z: 10", "CAD Blueprint HUD Overlay (pointer-events: none)"),
        ("Z: 13", "Top Command Deck & Telemetry Deck Cells"),
        ("Z: 20", "Stationary Conversational Flight Deck Terminal")
    ]
    for di, (zk, zv) in enumerate(depth_layers):
        dy = inset_y + 40 + di * 28
        lbl = patches.FancyBboxPatch((inset_x + 14, dy - 12), 48, 20, boxstyle="round,pad=1",
                                     edgecolor='#00f5ff', facecolor='#082042', linewidth=0.8)
        ax.add_patch(lbl)
        ax.text(inset_x + 38, dy + 2, zk, color='#00f5ff', fontsize=7.5, weight='bold', family='monospace', ha='center')
        ax.text(inset_x + 70, dy + 2, zv, color='#cbd5e1', fontsize=7.2, family='monospace')

    # -------------------------------------------------------------------------
    # MASTER ENGINEERING CAD TITLE BLOCK (BOTTOM RIGHT)
    # -------------------------------------------------------------------------
    tb_x = 1040
    tb_y = 860
    tb_w = 414
    tb_h = 194
    tb_box = patches.Rectangle((tb_x, tb_y), tb_w, tb_h, edgecolor='#00f5ff',
                               facecolor='#030f24', linewidth=1.6)
    ax.add_patch(tb_box)
    ax.plot([tb_x, tb_x + tb_w], [tb_y + 36, tb_y + 36], color='#00f5ff', linewidth=1.0)
    ax.plot([tb_x, tb_x + tb_w], [tb_y + 100, tb_y + 100], color='#00f5ff', linewidth=1.0)
    ax.plot([tb_x, tb_x + tb_w], [tb_y + 145, tb_y + 145], color='#00f5ff', linewidth=1.0)
    ax.plot([tb_x + 240, tb_x + 240], [tb_y + 100, tb_y + tb_h], color='#00f5ff', linewidth=1.0)

    ax.text(tb_x + tb_w / 2, tb_y + 24, "COGNEVANCE TECHNOLOGIES - AI & ML TASKS",
            color='#94a3b8', fontsize=8, weight='bold', family='monospace', ha='center')

    ax.text(tb_x + 14, tb_y + 56, "MASTER ARCHITECTURAL CAD BLUEPRINT", color='#00f5ff',
            fontsize=9.5, weight='bold', family='monospace')
    ax.text(tb_x + 14, tb_y + 74, "3D CINEMATIC UI SKELETON & STRUCTURAL PILLARS V3.0",
            color='#ffffff', fontsize=8.0, weight='bold', family='monospace')
    ax.text(tb_x + 14, tb_y + 90, "PURE UI WIREFRAME / ZERO SHADER METRIC SPECIFICATION",
            color='#38bdf8', fontsize=7.0, family='monospace')

    ax.text(tb_x + 14, tb_y + 118, "CANDIDATE: ANIKET", color='#ffffff', fontsize=8, family='monospace', weight='bold')
    ax.text(tb_x + 14, tb_y + 134, "ROLE: LEVEL 2 AI CHATBOT LEAD", color='#94a3b8', fontsize=7, family='monospace')

    ax.text(tb_x + 252, tb_y + 118, "QA / REVIEW: MR. PANDA", color='#ffffff', fontsize=8, family='monospace', weight='bold')
    ax.text(tb_x + 252, tb_y + 134, "STATUS: ARCHITECTURALLY VERIFIED", color='#10b981', fontsize=7, family='monospace')

    ax.text(tb_x + 14, tb_y + 164, "DRAWING NO: BP-UI-SKEL-V3.0", color='#00f5ff', fontsize=7.5, family='monospace')
    ax.text(tb_x + 14, tb_y + 180, "SCALE: 1:1 PIXEL / METRIC FRUSTUM", color='#94a3b8', fontsize=7, family='monospace')

    ax.text(tb_x + 252, tb_y + 164, "SYSTEM: LEVEL 2 NLP ENGINE", color='#00f5ff', fontsize=7.5, family='monospace')
    ax.text(tb_x + 252, tb_y + 180, "DATE: 2026-11-30 | REV: E4", color='#94a3b8', fontsize=7, family='monospace')

    # Save blueprint
    plt.tight_layout()
    artifact_path = r"C:\Users\as712\.gemini\antigravity\brain\947f355e-0e8c-4e72-b919-511478da5766\ui_skeleton_master_cad_blueprint.png"
    scratch_path = r"C:\Users\as712\.gemini\antigravity\scratch\cognevance_AIChatbot\static\renders\ui_skeleton_master_cad_blueprint.png"
    os.makedirs(os.path.dirname(scratch_path), exist_ok=True)

    plt.savefig(artifact_path, facecolor='#051329', edgecolor='none', dpi=200)
    plt.savefig(scratch_path, facecolor='#051329', edgecolor='none', dpi=200)
    plt.close()
    print("SUCCESS: Master UI Skeleton CAD Blueprint Image Generated!")

if __name__ == "__main__":
    generate_ui_blueprint()
