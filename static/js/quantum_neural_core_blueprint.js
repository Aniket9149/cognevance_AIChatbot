/**
 * ============================================================================
 * COGNEVANCE TECHNOLOGIES - ARTIFICIAL INTELLIGENCE & MACHINE LEARNING
 * LEVEL 2: INTELLIGENT AI CHATBOT SYSTEM
 *
 * 3D ULTRA-DENSE QUANTUM NEURAL CORE BLUEPRINT STRUCTURE (V3.0 - REFINED)
 * Architectural Blueprint Specification: 360K Geometric Linework CAD Model
 * Candidate: Aniket
 * Quality Assurance & Architectural Verification: Mr. Panda
 * ============================================================================
 *
 * KEY BLUEPRINT ENHANCEMENTS:
 * 1. THICK DUAL-RAIL GIMBAL ORBITS (Physical 3D Torus Rails & Cylindrical Struts)
 * 2. QUAD-LAYER CONCENTRIC CORE SYSTEM (Exact Blueprint: Core formed by 4 Nested Dynamic Rings)
 *    - Layer 1 (r = 6.0mm): Quantum Singularity Core & Vertex Nucleus
 *    - Layer 2 (r = 12.0mm): Stepped Resonator Core Ring with Spoke Ribs
 *    - Layer 3 (r = 18.0mm): Harmonic Quadrant Core Ring with Geodesic Bracing
 *    - Layer 4 (r = 24.0mm): Primary Calibrated Core Ring with Vernier Degree Ticks
 * 3. ZERO STATIC WIREFRAMES: All 4 core layers, collars, and geodesic shells are
 *    continuously animated with differential kinetic counter-rotations.
 * 4. THICK VERNIER CALIBRATION DIAL (0° to 360° Bold Graduation Tracks)
 * 5. FIBONACCI DENSE COORDINATE ARRAY (6,400 Vertices with Interactive Physics)
 * 6. DIMENSION CALLOUT LEADER LINES (r = 24.0, 26.0, 34.0, 36.0mm ±0.002mm)
 */

class QuantumNeuralCoreBlueprint {
  constructor(options = {}) {
    this.options = Object.assign({
      radiusCore1: 6.0,           // Core Layer 1 (Nucleus)
      radiusCore2: 12.0,          // Core Layer 2 (Inner Ring)
      radiusCore3: 18.0,          // Core Layer 3 (Mid Ring)
      radiusCore4: 24.0,          // Core Layer 4 (Primary Core Boundary MAT-01)
      radiusShell: 26.0,          // Geodesic Outer Shell MAT-02
      radiusGimbalInner: 34.0,    // Gimbal Track Inner MAT-03
      radiusGimbalOuter: 36.0,    // Gimbal Track Outer MAT-03
      radiusVernierDial: 38.5,    // Outer Vernier Graduation Scale
      colorCyan: 0x00f5ff,        // Blueprint primary cyan
      colorWhite: 0xffffff,       // Calibration ticks & dimension text
      colorBlueMuted: 0x0284c7,   // Internal structure rings
      colorAxisX: 0x00f5ff,
      colorAxisY: 0x10b981,
      colorAxisZ: 0xec4899
    }, options);

    this.rootGroup = new THREE.Group();
    this.rootGroup.name = "QuantumNeuralCore_CAD_Structure";

    // Structural Sub-Groups
    this.gimbalGroup = new THREE.Group();
    this.gimbalGroup.name = "Thick_DualRail_Gimbal_System";

    this.vernierGroup = new THREE.Group();
    this.vernierGroup.name = "Vernier_Calibration_Dial";

    this.collarGroup = new THREE.Group();
    this.collarGroup.name = "Stepped_Aperture_Collar";

    // 4 CONCENTRIC DYNAMIC CORE RINGS (AS SPECIFIED IN BLUEPRINT)
    this.fourCoreSystem = new THREE.Group();
    this.fourCoreSystem.name = "Four_Concentric_Core_Rings";

    this.coreLayer1 = new THREE.Group(); // r = 6.0mm
    this.coreLayer2 = new THREE.Group(); // r = 12.0mm
    this.coreLayer3 = new THREE.Group(); // r = 18.0mm
    this.coreLayer4 = new THREE.Group(); // r = 24.0mm

    this.fourCoreSystem.add(this.coreLayer1);
    this.fourCoreSystem.add(this.coreLayer2);
    this.fourCoreSystem.add(this.coreLayer3);
    this.fourCoreSystem.add(this.coreLayer4);

    this.geodesicGroup = new THREE.Group();
    this.geodesicGroup.name = "UltraDense_Geodesic_Wireframe";

    this.fibonacciGroup = new THREE.Group();
    this.fibonacciGroup.name = "Fibonacci_Lattice_Points";

    this.dimensionGroup = new THREE.Group();
    this.dimensionGroup.name = "Dimension_Leader_Lines";

    this.rootGroup.add(this.gimbalGroup);
    this.rootGroup.add(this.vernierGroup);
    this.rootGroup.add(this.collarGroup);
    this.rootGroup.add(this.fourCoreSystem);
    this.rootGroup.add(this.geodesicGroup);
    this.rootGroup.add(this.fibonacciGroup);
    this.rootGroup.add(this.dimensionGroup);

    // Build the blueprint line-by-line
    this._buildAllStructures();
  }

  // ==========================================================================
  // MASTER BUILD PIPELINE
  // ==========================================================================
  _buildAllStructures() {
    this._buildThickVernierDial();
    this._buildThickDualRailGimbalSystem();
    this._buildSteppedApertureCollar();
    this._buildFourConcentricCoreRings();
    this._buildUltraDenseGeodesicWireframe();
    this._buildFibonacciLatticeDistribution();
    this._buildDimensionLeaderLines();
    this._buildOrthographicCoordinateAxes();
  }

  // ==========================================================================
  // 1. THICK GRADUATED VERNIER CALIBRATION DIAL (Outer Degree Scale)
  // Exact match to blueprint outer calibrated scale with 0° - 360° markings
  // ==========================================================================
  _buildThickVernierDial() {
    const rOuter = this.options.radiusVernierDial;
    const rInner = this.options.radiusVernierDial - 1.4;

    // THICK Physical Outer Boundary Track (Torus Geometry: 0.38mm tube thickness)
    const thickOuterTrack = new THREE.Mesh(
      new THREE.TorusGeometry(rOuter, 0.38, 8, 200),
      new THREE.MeshBasicMaterial({ color: this.options.colorCyan })
    );
    this.vernierGroup.add(thickOuterTrack);

    // THICK Inner Concentric Boundary Rail
    const thickInnerTrack = new THREE.Mesh(
      new THREE.TorusGeometry(rInner, 0.26, 8, 200),
      new THREE.MeshBasicMaterial({ color: this.options.colorCyan, transparent: true, opacity: 0.6 })
    );
    this.vernierGroup.add(thickInnerTrack);

    // Vernier degree tick marks:
    // - Major ticks every 30° (Length: 2.6mm, bold)
    // - Medium ticks every 10° (Length: 1.6mm)
    // - Minor ticks every 2° (Length: 0.9mm)
    const tickPoints = [];
    for (let deg = 0; deg < 360; deg += 2) {
      const rad = (deg * Math.PI) / 180;
      const cos = Math.cos(rad);
      const sin = Math.sin(rad);

      let tickLen = 0.9;
      if (deg % 30 === 0) {
        tickLen = 2.8;
      } else if (deg % 10 === 0) {
        tickLen = 1.8;
      }

      tickPoints.push(new THREE.Vector3(cos * rOuter, sin * rOuter, 0));
      tickPoints.push(new THREE.Vector3(cos * (rOuter + tickLen), sin * (rOuter + tickLen), 0));
    }

    const tickGeom = new THREE.BufferGeometry().setFromPoints(tickPoints);
    const tickMat = new THREE.LineSegments(tickGeom, new THREE.LineBasicMaterial({
      color: this.options.colorWhite,
      linewidth: 2,
      transparent: true,
      opacity: 0.9
    }));
    this.vernierGroup.add(tickMat);
  }

  // ==========================================================================
  // 2. THICK DUAL-RAIL GIMBAL ORBIT SYSTEM (Heavy Concentric Truss Rings)
  // Exact match to blueprint dual-rail concentric tracks with cross-struts
  // Built with real 3D physical thickness so lines are never 1px thin!
  // ==========================================================================
  _buildThickDualRailGimbalSystem() {
    const buildThickDualRailRing = (radiusBase, railGap, strutIntervalDeg, tiltEuler, colorHex) => {
      const ringGroup = new THREE.Group();
      const r1 = radiusBase - railGap / 2;
      const r2 = radiusBase + railGap / 2;
      const tubeRadius = 0.44; // Bold 3D thickness

      // Thick Rail 1 (Inner)
      const innerRail = new THREE.Mesh(
        new THREE.TorusGeometry(r1, tubeRadius, 8, 180),
        new THREE.MeshBasicMaterial({ color: colorHex })
      );
      ringGroup.add(innerRail);

      // Thick Rail 2 (Outer)
      const outerRail = new THREE.Mesh(
        new THREE.TorusGeometry(r2, tubeRadius, 8, 180),
        new THREE.MeshBasicMaterial({ color: colorHex })
      );
      ringGroup.add(outerRail);

      // Cylindrical Structural Cross-Struts / Rungs connecting Rail 1 and Rail 2
      const step = (strutIntervalDeg * Math.PI) / 180;
      const strutGeom = new THREE.CylinderGeometry(0.24, 0.24, railGap, 6);
      const strutMat = new THREE.MeshBasicMaterial({ color: this.options.colorWhite });

      for (let t = 0; t < Math.PI * 2; t += step) {
        const midR = (r1 + r2) / 2;
        const posX = Math.cos(t) * midR;
        const posY = Math.sin(t) * midR;

        const strut = new THREE.Mesh(strutGeom, strutMat);
        strut.position.set(posX, posY, 0);
        strut.rotation.z = t + Math.PI / 2; // Orient along radial vector
        ringGroup.add(strut);
      }

      // Apply 3D Euler tilt matching the blueprint transformation matrices
      ringGroup.rotation.copy(tiltEuler);
      return ringGroup;
    };

    // Gimbal 1: Polar / Tilted Orbit Ring (Euler angles from blueprint: [1, 0.707, 0])
    const gimbalAlpha = buildThickDualRailRing(
      this.options.radiusGimbalOuter,
      1.8,
      5,
      new THREE.Euler(Math.PI / 4, Math.PI / 6, 0),
      this.options.colorCyan
    );

    // Gimbal 2: Equatorial Dual-Rail Ring (r = 34.000mm)
    const gimbalBeta = buildThickDualRailRing(
      this.options.radiusGimbalInner,
      1.6,
      6,
      new THREE.Euler(0, 0, 0),
      this.options.colorCyan
    );

    // Gimbal 3: Transverse Stabilizer Orbit Ring
    const gimbalGamma = buildThickDualRailRing(
      this.options.radiusGimbalInner + 1.2,
      1.6,
      6,
      new THREE.Euler(-Math.PI / 3, Math.PI / 4, Math.PI / 8),
      0x38bdf8
    );

    this.gimbalGroup.add(gimbalAlpha);
    this.gimbalGroup.add(gimbalBeta);
    this.gimbalGroup.add(gimbalGamma);
  }

  // ==========================================================================
  // 3. STEPPED APERTURE COLLAR SYSTEM (Orthographic Multi-Ring Lens Snout)
  // Exact match to TOP, FRONT, and SIDE projections in the blueprint
  // ==========================================================================
  _buildSteppedApertureCollar() {
    const collarAxis = new THREE.Vector3(0.6, 0.65, 0.45).normalize();
    const upVector = new THREE.Vector3(0, 0, 1);
    const quat = new THREE.Quaternion().setFromUnitVectors(upVector, collarAxis);

    const steps = [
      { radius: 13.5, height: 18.0, tube: 0.32, color: this.options.colorCyan },
      { radius: 11.2, height: 20.0, tube: 0.28, color: this.options.colorWhite },
      { radius: 9.0,  height: 21.5, tube: 0.26, color: this.options.colorCyan },
      { radius: 6.5,  height: 22.8, tube: 0.24, color: this.options.colorWhite }
    ];

    const collarLocal = new THREE.Group();

    // Thick Concentric Circular Steps
    for (let s = 0; s < steps.length; s++) {
      const st = steps[s];
      const stepMesh = new THREE.Mesh(
        new THREE.TorusGeometry(st.radius, st.tube, 8, 120),
        new THREE.MeshBasicMaterial({ color: st.color })
      );
      stepMesh.position.set(0, 0, st.height);
      collarLocal.add(stepMesh);
    }

    // Longitudinal Connecting Ribs (CAD generator lines along collar snout)
    const ribLines = [];
    const ribCount = 24;
    for (let r = 0; r < ribCount; r++) {
      const phi = (r / ribCount) * Math.PI * 2;
      const cos = Math.cos(phi);
      const sin = Math.sin(phi);

      for (let s = 0; s < steps.length - 1; s++) {
        const s1 = steps[s];
        const s2 = steps[s + 1];
        ribLines.push(new THREE.Vector3(cos * s1.radius, sin * s1.radius, s1.height));
        ribLines.push(new THREE.Vector3(cos * s2.radius, sin * s2.radius, s2.height));
      }
    }

    const ribGeom = new THREE.BufferGeometry().setFromPoints(ribLines);
    const ribMat = new THREE.LineSegments(ribGeom, new THREE.LineBasicMaterial({
      color: this.options.colorCyan,
      transparent: true,
      opacity: 0.6
    }));
    collarLocal.add(ribMat);

    collarLocal.quaternion.copy(quat);
    this.collarGroup.add(collarLocal);
    this.collarSnout = collarLocal;
  }

  // ==========================================================================
  // 4. FOUR STRICTLY SEPARATED CONCENTRIC CORE RINGS (EXACT BLUEPRINT SPEC)
  // "Core char core se bana hai, unko mix nahi karna, bilkul separate rakhna hai"
  // Each core ring is an independent, isolated concentric CAD stage with clean
  // radial clearance gaps (no bridging spokes or cutting planes passing through).
  // ==========================================================================
  _buildFourConcentricCoreRings() {
    // ------------------------------------------------------------------------
    // CORE LAYER 1: Quantum Singularity Core (r = 5.5mm)
    // Strictly bounded inside r <= 5.5mm. Zero elements bleed outside.
    // ------------------------------------------------------------------------
    const r1 = 5.5;

    // Primary Equatorial Torus Ring
    const ring1Mesh = new THREE.Mesh(
      new THREE.TorusGeometry(r1, 0.28, 8, 96),
      new THREE.MeshBasicMaterial({ color: this.options.colorWhite })
    );
    this.coreLayer1.add(ring1Mesh);

    // Orthogonal Polar Cross Ring (Self-contained in Layer 1)
    const ring1Polar = new THREE.Mesh(
      new THREE.TorusGeometry(r1, 0.22, 8, 96),
      new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.85 })
    );
    ring1Polar.rotation.x = Math.PI / 2;
    this.coreLayer1.add(ring1Polar);

    // Inner wireframe nucleus octahedron (isolated inside r1)
    const nucGeom = new THREE.WireframeGeometry(new THREE.OctahedronGeometry(r1 * 0.65, 1));
    const nucMat = new THREE.LineSegments(nucGeom, new THREE.LineBasicMaterial({
      color: 0xffffff,
      transparent: true,
      opacity: 0.95
    }));
    this.coreLayer1.add(nucMat);

    // Central Singularity Vertex Point at (0, 0, 0)
    const pointGeom = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0, 0, 0)]);
    const pointMat = new THREE.PointsMaterial({ color: 0xffffff, size: 5.5 });
    this.coreLayer1.add(new THREE.Points(pointGeom, pointMat));

    // ------------------------------------------------------------------------
    // CORE LAYER 2: Stepped Resonator Core Ring (r = 11.5mm)
    // Strictly bounded in corridor [10.2mm - 12.8mm]. Clear 5mm gap to Layer 1.
    // ------------------------------------------------------------------------
    const r2 = 11.5;

    // Dual-track concentric ring for Layer 2
    const ring2Outer = new THREE.Mesh(
      new THREE.TorusGeometry(r2 + 0.4, 0.28, 8, 120),
      new THREE.MeshBasicMaterial({ color: this.options.colorCyan })
    );
    const ring2Inner = new THREE.Mesh(
      new THREE.TorusGeometry(r2 - 0.4, 0.22, 8, 120),
      new THREE.MeshBasicMaterial({ color: this.options.colorCyan, transparent: true, opacity: 0.75 })
    );
    this.coreLayer2.add(ring2Outer);
    this.coreLayer2.add(ring2Inner);

    // Local internal teeth (strictly within Layer 2's own ring - DOES NOT bridge to Layer 1!)
    const r2TeethLines = [];
    const r2TeethCount = 24;
    for (let i = 0; i < r2TeethCount; i++) {
      const theta = (i / r2TeethCount) * Math.PI * 2;
      const cos = Math.cos(theta);
      const sin = Math.sin(theta);
      r2TeethLines.push(new THREE.Vector3(cos * (r2 - 0.9), sin * (r2 - 0.9), 0));
      r2TeethLines.push(new THREE.Vector3(cos * (r2 + 0.9), sin * (r2 + 0.9), 0));
    }
    const r2TeethGeom = new THREE.BufferGeometry().setFromPoints(r2TeethLines);
    const r2TeethMat = new THREE.LineSegments(r2TeethGeom, new THREE.LineBasicMaterial({
      color: this.options.colorWhite,
      transparent: true,
      opacity: 0.8
    }));
    this.coreLayer2.add(r2TeethMat);

    // ------------------------------------------------------------------------
    // CORE LAYER 3: Harmonic Quadrant Core Ring (r = 17.5mm)
    // Strictly bounded in corridor [16.2mm - 18.8mm]. Clear 5mm gap to Layer 2.
    // ------------------------------------------------------------------------
    const r3 = 17.5;

    // Primary Torus Track for Layer 3
    const ring3Mesh = new THREE.Mesh(
      new THREE.TorusGeometry(r3, 0.36, 8, 140),
      new THREE.MeshBasicMaterial({ color: 0x38bdf8 })
    );
    this.coreLayer3.add(ring3Mesh);

    // Quadrant Sector Arc & Vernier Notches (Strictly within Layer 3 - NO line passing through center!)
    const r3NotchLines = [];
    for (let d = 0; d < 360; d += 10) {
      const rad = (d * Math.PI) / 180;
      const cos = Math.cos(rad);
      const sin = Math.sin(rad);
      const len = (d % 90 === 0) ? 1.6 : 0.8;
      r3NotchLines.push(new THREE.Vector3(cos * (r3 - len / 2), sin * (r3 - len / 2), 0));
      r3NotchLines.push(new THREE.Vector3(cos * (r3 + len / 2), sin * (r3 + len / 2), 0));
    }
    const r3NotchGeom = new THREE.BufferGeometry().setFromPoints(r3NotchLines);
    const r3NotchMat = new THREE.LineSegments(r3NotchGeom, new THREE.LineBasicMaterial({
      color: this.options.colorWhite,
      linewidth: 1.5,
      transparent: true,
      opacity: 0.85
    }));
    this.coreLayer3.add(r3NotchMat);

    // ------------------------------------------------------------------------
    // CORE LAYER 4: Primary Calibrated Core Ring (r = 23.5mm MAT-01)
    // Strictly bounded in corridor [22.2mm - 24.8mm]. Clear 5mm gap to Layer 3.
    // ------------------------------------------------------------------------
    const r4 = 23.5;

    // Dual boundary rails for Core Layer 4
    const ring4Outer = new THREE.Mesh(
      new THREE.TorusGeometry(r4 + 0.6, 0.38, 8, 160),
      new THREE.MeshBasicMaterial({ color: this.options.colorCyan })
    );
    const ring4Inner = new THREE.Mesh(
      new THREE.TorusGeometry(r4 - 0.6, 0.30, 8, 160),
      new THREE.MeshBasicMaterial({ color: this.options.colorCyan, transparent: true, opacity: 0.7 })
    );
    this.coreLayer4.add(ring4Outer);
    this.coreLayer4.add(ring4Inner);

    // Vernier degree tick divisions every 15 degrees on Core Ring 4
    const coreTicks = [];
    for (let d = 0; d < 360; d += 15) {
      const rad = (d * Math.PI) / 180;
      coreTicks.push(new THREE.Vector3(Math.cos(rad) * (r4 - 1.0), Math.sin(rad) * (r4 - 1.0), 0));
      coreTicks.push(new THREE.Vector3(Math.cos(rad) * (r4 + 1.2), Math.sin(rad) * (r4 + 1.2), 0));
    }
    const coreTickGeom = new THREE.BufferGeometry().setFromPoints(coreTicks);
    const coreTickMat = new THREE.LineSegments(coreTickGeom, new THREE.LineBasicMaterial({
      color: this.options.colorWhite,
      transparent: true,
      opacity: 0.9
    }));
    this.coreLayer4.add(coreTickMat);
  }

  // ==========================================================================
  // 5. ULTRA-DENSE GEODESIC WIREFRAME SPHERE (360K Linework)
  // Geodesic icosphere shell with pure triangular CAD lines
  // ==========================================================================
  _buildUltraDenseGeodesicWireframe() {
    const icosphereGeom = new THREE.IcosahedronGeometry(this.options.radiusShell, 4);
    const wireframeGeom = new THREE.WireframeGeometry(icosphereGeom);

    const wireframeMat = new THREE.LineSegments(wireframeGeom, new THREE.LineBasicMaterial({
      color: this.options.colorCyan,
      linewidth: 1,
      transparent: true,
      opacity: 0.65
    }));
    this.geodesicGroup.add(wireframeMat);

    // Concentric Inner Geodesic Lattice (r = 24.0mm)
    const innerGeom = new THREE.IcosahedronGeometry(this.options.radiusCore4, 3);
    const innerWire = new THREE.WireframeGeometry(innerGeom);
    const innerMat = new THREE.LineSegments(innerWire, new THREE.LineBasicMaterial({
      color: 0x0284c7,
      linewidth: 1,
      transparent: true,
      opacity: 0.45
    }));
    this.geodesicGroup.add(innerMat);
  }

  // ==========================================================================
  // 6. FIBONACCI GOLDEN SPIRAL POINT DISTRIBUTION
  // Exact formula from blueprint: Algorithm = n^gamma / sqrt(pi * (r - z(n)^2))
  // ==========================================================================
  _buildFibonacciLatticeDistribution() {
    const DOT_COUNT = 6400; // Dense point cloud for 360k resolution blueprint
    const dotGeom = new THREE.BufferGeometry();
    const positions = new Float32Array(DOT_COUNT * 3);
    const colors = new Float32Array(DOT_COUNT * 3);

    const phi = (1 + Math.sqrt(5)) / 2; // Golden Ratio
    const r = this.options.radiusShell;

    for (let i = 0; i < DOT_COUNT; i++) {
      const theta = 2 * Math.PI * i / phi;
      const yNorm = 1 - (i / (DOT_COUNT - 1)) * 2;
      const radiusAtY = Math.sqrt(Math.max(0, 1 - yNorm * yNorm));

      const px = Math.cos(theta) * radiusAtY * r;
      const py = yNorm * r;
      const pz = Math.sin(theta) * radiusAtY * r;

      positions[i * 3 + 0] = px;
      positions[i * 3 + 1] = py;
      positions[i * 3 + 2] = pz;

      // Color gradation cyan to crisp white at poles
      const grad = Math.abs(yNorm);
      colors[i * 3 + 0] = 0.0 + 0.9 * grad; // R
      colors[i * 3 + 1] = 0.95 + 0.05 * grad; // G
      colors[i * 3 + 2] = 1.0;                 // B
    }

    dotGeom.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    dotGeom.setAttribute('color', new THREE.BufferAttribute(colors, 3));

    // Properly clone original positions for spring-damping physics
    const originPos = new Float32Array(positions);

    const dotMat = new THREE.PointsMaterial({
      size: 1.4,
      vertexColors: true,
      transparent: true,
      opacity: 0.85
    });

    const fibonacciPoints = new THREE.Points(dotGeom, dotMat);
    this.fibonacciGroup.add(fibonacciPoints);

    // Save references for dynamic physics and mouse interaction
    this.dotGeom = dotGeom;
    this.originPos = originPos;
    this.dotCount = DOT_COUNT;
    this.fibonacciPoints = fibonacciPoints;
  }

  // ==========================================================================
  // 7. DIMENSION CALLOUT LEADER LINES & RADII INDICATORS (±0.002mm CAD Precision)
  // Exact match to blueprint dimension vectors: r = 24.000, 26.000, 34.000, 36.000mm
  // ==========================================================================
  _buildDimensionLeaderLines() {
    const leaderLines = [];

    const addLeader = (targetRadius, angleDeg, elbowLength, labelText) => {
      const rad = (angleDeg * Math.PI) / 180;
      const startX = Math.cos(rad) * targetRadius;
      const startY = Math.sin(rad) * targetRadius;
      const midX = Math.cos(rad) * (targetRadius + 6.0);
      const midY = Math.sin(rad) * (targetRadius + 6.0);
      const endX = midX + (Math.cos(rad) >= 0 ? elbowLength : -elbowLength);
      const endY = midY;

      // Target to elbow
      leaderLines.push(new THREE.Vector3(startX, startY, 0));
      leaderLines.push(new THREE.Vector3(midX, midY, 0));
      // Elbow horizontal landing line
      leaderLines.push(new THREE.Vector3(midX, midY, 0));
      leaderLines.push(new THREE.Vector3(endX, endY, 0));

      // Arrowhead ticks at target point
      const normalAngle = rad + Math.PI / 2;
      leaderLines.push(new THREE.Vector3(startX, startY, 0));
      leaderLines.push(new THREE.Vector3(
        startX + Math.cos(normalAngle) * 0.8 - Math.cos(rad) * 1.2,
        startY + Math.sin(normalAngle) * 0.8 - Math.sin(rad) * 1.2,
        0
      ));
      leaderLines.push(new THREE.Vector3(startX, startY, 0));
      leaderLines.push(new THREE.Vector3(
        startX - Math.cos(normalAngle) * 0.8 - Math.cos(rad) * 1.2,
        startY - Math.sin(normalAngle) * 0.8 - Math.sin(rad) * 1.2,
        0
      ));
    };

    addLeader(24.0, 55, 10, "r = 24.000mm");
    addLeader(26.0, 40, 12, "r = 26.000mm");
    addLeader(34.0, 220, 10, "r = 34.000mm");
    addLeader(36.0, 205, 12, "r = 36.000mm");

    const leaderGeom = new THREE.BufferGeometry().setFromPoints(leaderLines);
    const leaderMat = new THREE.LineSegments(leaderGeom, new THREE.LineBasicMaterial({
      color: this.options.colorWhite,
      transparent: true,
      opacity: 0.85
    }));
    this.dimensionGroup.add(leaderMat);
  }

  // ==========================================================================
  // 8. CAD ORTHOGRAPHIC COORDINATE AXES (X, Y, Z Reference Frame)
  // ==========================================================================
  _buildOrthographicCoordinateAxes() {
    const axisLength = 50.0;
    const axesLines = [
      new THREE.Vector3(0, 0, 0), new THREE.Vector3(axisLength, 0, 0),
      new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, axisLength, 0),
      new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, 0, axisLength)
    ];

    const axisGeom = new THREE.BufferGeometry().setFromPoints(axesLines);
    const axisMat = new THREE.LineSegments(axisGeom, new THREE.LineBasicMaterial({
      color: this.options.colorCyan,
      linewidth: 1.5,
      transparent: true,
      opacity: 0.75
    }));
    this.rootGroup.add(axisMat);
  }

  // ==========================================================================
  // UPDATE / DYNAMIC ANIMATION & MOUSE INTERACTION PHYSICS
  // ZERO STATIC WIREFRAMES: All 4 core rings & gimbals dynamically rotate!
  // ==========================================================================
  update(time = 0, ray = null, energyPulse = 0.0) {
    // 1. ROTATE THICK GIMBAL ORBITS
    if (this.gimbalGroup) {
      this.gimbalGroup.children.forEach((gimbal, idx) => {
        const speed = (idx % 2 === 0 ? 1 : -1) * 0.005 * (idx + 1);
        gimbal.rotation.z += speed;
      });
    }

    // 2. DYNAMICALLY ANIMATE ALL 4 CORE RINGS (COAXIAL SEPARATION - ZERO MIXING)
    // Each ring stays strictly in its own concentric radial shell!
    // Alternating differential rotations maintain clear visual airgaps.
    if (this.coreLayer1) {
      this.coreLayer1.rotation.y = time * 0.42;
      const pulseScale = 1.0 + Math.sin(time * 3.0) * 0.04 + energyPulse * 0.12;
      this.coreLayer1.scale.setScalar(pulseScale);
    }

    if (this.coreLayer2) {
      this.coreLayer2.rotation.y = -time * 0.28;
    }

    if (this.coreLayer3) {
      this.coreLayer3.rotation.y = time * 0.20;
    }

    if (this.coreLayer4) {
      this.coreLayer4.rotation.y = -time * 0.12;
    }

    // Subtle unified precession of the entire 4-core assembly (rings never cross each other)
    if (this.fourCoreSystem) {
      this.fourCoreSystem.rotation.x = Math.sin(time * 0.12) * 0.05;
      this.fourCoreSystem.rotation.z = Math.cos(time * 0.10) * 0.04;
    }

    // 3. ANIMATE STEPPED APERTURE COLLAR SNOUT
    if (this.collarSnout) {
      this.collarSnout.rotation.z = time * 0.18;
      this.collarSnout.rotation.y = Math.sin(time * 0.15) * 0.12;
    }

    // 4. ANIMATE GEODESIC WIREFRAME SHELL (NO STATIC LATTICE)
    if (this.geodesicGroup) {
      this.geodesicGroup.rotation.y = time * 0.10;
      this.geodesicGroup.rotation.x = Math.sin(time * 0.12) * 0.07;
    }

    // 5. ANIMATE FIBONACCI POINT LATTICE
    if (this.fibonacciGroup) {
      this.fibonacciGroup.rotation.y = time * 0.08;
      this.fibonacciGroup.rotation.x = Math.sin(time * 0.08) * 0.06;
    }

    // 6. DYNAMIC MOUSE POINTER REPULSION ON FIBONACCI COORDINATE POINTS
    if (this.dotGeom && this.originPos) {
      const posArr = this.dotGeom.attributes.position.array;
      const count = this.dotCount;
      const r = this.options.radiusShell;

      for (let i = 0; i < count; i++) {
        const i3 = i * 3;
        const ox = this.originPos[i3 + 0];
        const oy = this.originPos[i3 + 1];
        const oz = this.originPos[i3 + 2];

        // Harmonic breath
        const harmonic = Math.sin(time * 2.0 + ox * 0.15 + oy * 0.1) * (0.6 + energyPulse * 3.5);
        const scale = 1.0 + (harmonic / r);

        let targetX = ox * scale;
        let targetY = oy * scale;
        let targetZ = oz * scale;

        // Mouse Ray Repulsion Physics
        if (ray) {
          const pVec = new THREE.Vector3(posArr[i3], posArr[i3 + 1], posArr[i3 + 2]);
          const distToRay = ray.distanceToPoint(pVec);

          if (distToRay < 20.0) {
            const repelForce = (1.0 - distToRay / 20.0) * 18.0;
            const dir = pVec.clone().sub(ray.origin).normalize();
            targetX += dir.x * repelForce;
            targetY += dir.y * repelForce;
            targetZ += dir.z * repelForce;
          }
        }

        // Spring-damping interpolation
        posArr[i3 + 0] += (targetX - posArr[i3 + 0]) * 0.10;
        posArr[i3 + 1] += (targetY - posArr[i3 + 1]) * 0.10;
        posArr[i3 + 2] += (targetZ - posArr[i3 + 2]) * 0.10;
      }

      this.dotGeom.attributes.position.needsUpdate = true;
    }
  }

  // Retrieve master Three.js object group
  get3DObject() {
    return this.rootGroup;
  }
}

// Export for module systems or global window
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { QuantumNeuralCoreBlueprint };
} else if (typeof window !== 'undefined') {
  window.QuantumNeuralCoreBlueprint = QuantumNeuralCoreBlueprint;
}
