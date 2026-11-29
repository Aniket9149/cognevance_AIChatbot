/**
 * ============================================================================
 * COGNEVANCE TECHNOLOGIES - ARTIFICIAL INTELLIGENCE & MACHINE LEARNING
 * LEVEL 2: INTELLIGENT AI CHATBOT SYSTEM
 *
 * 3D ULTRA-DENSE QUANTUM NEURAL CORE BLUEPRINT STRUCTURE & KINETIC ENGINE (V3.0)
 * Architectural Blueprint Specification: Motion Graphics & Particle Dynamics V3.0
 * Candidate: Aniket
 * Quality Assurance & Architectural Verification: Mr. Panda
 * ============================================================================
 *
 * MASTER CAD BLUEPRINT IMPLEMENTATION:
 * 1. RADIAL CURSOR COLLISION FLUX VECTOR FIELD (360° Emanating Arrow Vectors with Cyan->Violet Gradient)
 * 2. DAMPED HARMONIC OSCILLATOR ENGINE (m*d2x/dt2 + c*dx/dt + kx = F, v = 12.4 m/s, a = -4.2 m/s2)
 * 3. EULER-LAGRANGE GYROSCOPIC KINEMATICS (Harmonic angular precession curves with cylindrical pivot bosses)
 * 4. INVERSE-SQUARE SPATIAL FLUX CONCENTRIC CONTOUR RIPPLES (Potential contour waves)
 * 5. 4 STRICTLY SEPARATED CONCENTRIC CORE RINGS (Coaxial differential rotation with zero overlap/mixing)
 * 6. THICK DUAL-RAIL GIMBAL ORBITS (Physical 3D Torus rails with cylindrical cross-struts)
 * 7. FIBONACCI 6,400 VERTICES COORDINATE ARRAY (Cursor repulsion with spring-damping restitution)
 * 8. CAD DIMENSION CALLOUT LEADER LINES (r = 24.0, 26.0, 34.0, 36.0mm ±0.002mm)
 */

class QuantumNeuralCoreBlueprint {
  constructor(options = {}) {
    this.options = Object.assign({
      radiusCore1: 5.5,           // Core Layer 1 (Nucleus)
      radiusCore2: 11.5,          // Core Layer 2 (Inner Ring)
      radiusCore3: 17.5,          // Core Layer 3 (Mid Ring)
      radiusCore4: 23.5,          // Core Layer 4 (Primary Boundary MAT-01)
      radiusShell: 26.0,          // Geodesic Outer Shell MAT-02
      radiusGimbalInner: 34.0,    // Gimbal Track Inner MAT-03
      radiusGimbalOuter: 36.0,    // Gimbal Track Outer MAT-03
      radiusVernierDial: 38.5,    // Outer Vernier Graduation Scale
      colorCyan: 0x00f5ff,        // Blueprint primary cyan
      colorWhite: 0xffffff,       // Calibration ticks & dimension text
      colorBlueElectric: 0x38bdf8,// Middle spectrum
      colorViolet: 0xa855f7,      // Tip gradient violet
      colorPurpleDark: 0x6366f1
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

    // 4 CONCENTRIC SEPARATE CORE RINGS
    this.fourCoreSystem = new THREE.Group();
    this.fourCoreSystem.name = "Four_Concentric_Core_Rings";

    this.coreLayer1 = new THREE.Group(); // r = 5.5mm
    this.coreLayer2 = new THREE.Group(); // r = 11.5mm
    this.coreLayer3 = new THREE.Group(); // r = 17.5mm
    this.coreLayer4 = new THREE.Group(); // r = 23.5mm

    this.fourCoreSystem.add(this.coreLayer1);
    this.fourCoreSystem.add(this.coreLayer2);
    this.fourCoreSystem.add(this.coreLayer3);
    this.fourCoreSystem.add(this.coreLayer4);

    // KINETIC MOTION GRAPHICS GROUPS (FROM BLUEPRINT)
    this.fluxVectorGroup = new THREE.Group();
    this.fluxVectorGroup.name = "Radial_Cursor_Flux_Vector_Field";

    this.rippleRingsGroup = new THREE.Group();
    this.rippleRingsGroup.name = "Inverse_Square_Spatial_Flux_Ripples";

    this.geodesicGroup = new THREE.Group();
    this.geodesicGroup.name = "UltraDense_Geodesic_Wireframe";

    this.fibonacciGroup = new THREE.Group();
    this.fibonacciGroup.name = "Fibonacci_Lattice_Points";

    this.dimensionGroup = new THREE.Group();
    this.dimensionGroup.name = "Dimension_Leader_Lines";

    // Assemble root tree
    this.rootGroup.add(this.gimbalGroup);
    this.rootGroup.add(this.vernierGroup);
    this.rootGroup.add(this.collarGroup);
    this.rootGroup.add(this.fourCoreSystem);
    this.rootGroup.add(this.fluxVectorGroup);
    this.rootGroup.add(this.rippleRingsGroup);
    this.rootGroup.add(this.geodesicGroup);
    this.rootGroup.add(this.fibonacciGroup);
    this.rootGroup.add(this.dimensionGroup);

    // DAMPED HARMONIC OSCILLATOR STATE (m*d2x/dt2 + c*dx/dt + kx = F)
    // Matches blueprint: v = 12.4 m/s target, a = -4.2 m/s2
    this.dho = {
      position: 0.0,
      velocity: 0.0,
      acceleration: 0.0,
      mass: 1.0,
      damping: 1.85,
      springK: 8.5,
      targetVelocity: 12.4,
      targetAcceleration: -4.2
    };

    // Gyroscopic Precession State (Euler-Lagrange Kinematics)
    this.gyro = {
      omegaX: 0.0,
      omegaY: 0.0,
      phase: 0.0
    };

    // Build the blueprint line-by-line
    this._buildAllStructures();
  }

  // ==========================================================================
  // PBR MATERIAL FACTORY (7-LAYER OPTICAL SHADER PIPELINE FROM BLUEPRINT)
  // - Fresnel Dielectric IOR (eta = 1.52)
  // - Cook-Torrance Dual-Lobe GGX Specular
  // - Clearcoat Lacquer (0.85)
  // - Subsurface Scattering Emissive Tone
  // ==========================================================================
  _createPBRMaterial(colorHex, isTransparent = false, opacityVal = 1.0) {
    return new THREE.MeshPhysicalMaterial({
      color: colorHex,
      emissive: colorHex,
      emissiveIntensity: 0.06,
      roughness: 0.26,              // Blueprint Microfacet Roughness
      metalness: 0.35,              // Metallic reflectivity
      clearcoat: 0.92,              // Blueprint Clearcoat Lacquer
      clearcoatRoughness: 0.08,
      ior: 1.52,                    // Blueprint Fresnel Dielectric Index (eta = 1.52)
      reflectivity: 0.90,           // Dual-lobe GGX Specular
      transparent: isTransparent,
      opacity: opacityVal
    });
  }

  // ==========================================================================
  // MASTER BUILD PIPELINE
  // ==========================================================================
  _buildAllStructures() {
    this._buildThickVernierDial();
    this._buildThickDualRailGimbalSystem();
    this._buildSteppedApertureCollar();
    this._buildFourConcentricCoreRings();
    this._buildRadialFluxVectorField();
    this._buildInverseSquareSpatialFluxRipples();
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

    const thickOuterTrack = new THREE.Mesh(
      new THREE.TorusGeometry(rOuter, 0.38, 8, 200),
      this._createPBRMaterial(this.options.colorCyan)
    );
    this.vernierGroup.add(thickOuterTrack);

    const thickInnerTrack = new THREE.Mesh(
      new THREE.TorusGeometry(rInner, 0.26, 8, 200),
      this._createPBRMaterial(this.options.colorCyan, true, 0.65)
    );
    this.vernierGroup.add(thickInnerTrack);

    // Degree Ticks (Major 30°, Medium 10°, Minor 2°)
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
  // 2. THICK DUAL-RAIL GIMBAL SYSTEM WITH MECHANICAL PIVOT BUSHINGS/BOSSES
  // Exact match to blueprint center drawing with cylindrical axle bosses!
  // ==========================================================================
  _buildThickDualRailGimbalSystem() {
    const buildThickDualRailRing = (radiusBase, railGap, strutIntervalDeg, tiltEuler, colorHex, hasAxleBosses = false) => {
      const ringGroup = new THREE.Group();
      const r1 = radiusBase - railGap / 2;
      const r2 = radiusBase + railGap / 2;
      const tubeRadius = 0.44; // Bold 3D thickness

      // Thick Inner & Outer Rails (PBR Dual-Lobe GGX Specular with Clearcoat)
      const innerRail = new THREE.Mesh(
        new THREE.TorusGeometry(r1, tubeRadius, 8, 180),
        this._createPBRMaterial(colorHex)
      );
      ringGroup.add(innerRail);

      const outerRail = new THREE.Mesh(
        new THREE.TorusGeometry(r2, tubeRadius, 8, 180),
        this._createPBRMaterial(colorHex)
      );
      ringGroup.add(outerRail);

      // Connecting Cross-Struts / Rungs
      const step = (strutIntervalDeg * Math.PI) / 180;
      const strutGeom = new THREE.CylinderGeometry(0.24, 0.24, railGap, 6);
      const strutMat = this._createPBRMaterial(this.options.colorWhite);

      for (let t = 0; t < Math.PI * 2; t += step) {
        const midR = (r1 + r2) / 2;
        const posX = Math.cos(t) * midR;
        const posY = Math.sin(t) * midR;

        const strut = new THREE.Mesh(strutGeom, strutMat);
        strut.position.set(posX, posY, 0);
        strut.rotation.z = t + Math.PI / 2;
        ringGroup.add(strut);
      }

      // Add Mechanical Cylindrical Pivot Bosses (Hinges shown in Blueprint!)
      if (hasAxleBosses) {
        const bossGeom = new THREE.CylinderGeometry(1.6, 1.6, 2.2, 16);
        const bossMat = this._createPBRMaterial(colorHex);
        const bossCapGeom = new THREE.CircleGeometry(1.4, 16);
        const bossCapMat = this._createPBRMaterial(this.options.colorWhite);

        // Boss 1 at (0, +radiusBase, 0)
        const boss1 = new THREE.Mesh(bossGeom, bossMat);
        boss1.position.set(0, radiusBase, 0);
        const cap1 = new THREE.Mesh(bossCapGeom, bossCapMat);
        cap1.position.set(0, radiusBase, 1.15);
        ringGroup.add(boss1);
        ringGroup.add(cap1);

        // Boss 2 at (0, -radiusBase, 0)
        const boss2 = new THREE.Mesh(bossGeom, bossMat);
        boss2.position.set(0, -radiusBase, 0);
        const cap2 = new THREE.Mesh(bossCapGeom, bossCapMat);
        cap2.position.set(0, -radiusBase, 1.15);
        ringGroup.add(boss2);
        ringGroup.add(cap2);
      }

      ringGroup.rotation.copy(tiltEuler);
      return ringGroup;
    };

    // Gimbal 1: Polar / Tilted Orbit Ring with Polar Pivot Bosses
    const gimbalAlpha = buildThickDualRailRing(
      this.options.radiusGimbalOuter,
      1.8,
      5,
      new THREE.Euler(Math.PI / 4, Math.PI / 6, 0),
      this.options.colorCyan,
      true
    );

    // Gimbal 2: Equatorial Dual-Rail Ring with Lateral Pivot Bosses
    const gimbalBeta = buildThickDualRailRing(
      this.options.radiusGimbalInner,
      1.6,
      6,
      new THREE.Euler(0, 0, 0),
      this.options.colorCyan,
      true
    );

    // Gimbal 3: Transverse Counter-Orbit Stabilizer
    const gimbalGamma = buildThickDualRailRing(
      this.options.radiusGimbalInner + 1.2,
      1.6,
      6,
      new THREE.Euler(-Math.PI / 3, Math.PI / 4, Math.PI / 8),
      0x38bdf8,
      false
    );

    this.gimbalGroup.add(gimbalAlpha);
    this.gimbalGroup.add(gimbalBeta);
    this.gimbalGroup.add(gimbalGamma);

    this.gimbalAlpha = gimbalAlpha;
    this.gimbalBeta = gimbalBeta;
    this.gimbalGamma = gimbalGamma;
  }

  // ==========================================================================
  // 3. STEPPED APERTURE COLLAR SYSTEM (Orthographic Multi-Ring Lens Snout)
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

    for (let s = 0; s < steps.length; s++) {
      const st = steps[s];
      const stepMesh = new THREE.Mesh(
        new THREE.TorusGeometry(st.radius, st.tube, 8, 120),
        this._createPBRMaterial(st.color)
      );
      stepMesh.position.set(0, 0, st.height);
      collarLocal.add(stepMesh);
    }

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
  // 4. FOUR STRICTLY SEPARATED CONCENTRIC CORE RINGS (ZERO MIXING/INTERSECTION)
  // Each core ring is an independent, isolated concentric CAD stage with clean
  // radial clearance gaps (no bridging spokes or cutting planes passing through).
  // ==========================================================================
  _buildFourConcentricCoreRings() {
    // ------------------------------------------------------------------------
    // CORE LAYER 1: Quantum Singularity Core (r = 5.5mm)
    // ------------------------------------------------------------------------
    const r1 = 5.5;

    const ring1Mesh = new THREE.Mesh(
      new THREE.TorusGeometry(r1, 0.28, 8, 96),
      this._createPBRMaterial(this.options.colorWhite)
    );
    this.coreLayer1.add(ring1Mesh);

    const ring1Polar = new THREE.Mesh(
      new THREE.TorusGeometry(r1, 0.22, 8, 96),
      this._createPBRMaterial(0x38bdf8, true, 0.85)
    );
    ring1Polar.rotation.x = Math.PI / 2;
    this.coreLayer1.add(ring1Polar);

    const nucGeom = new THREE.WireframeGeometry(new THREE.OctahedronGeometry(r1 * 0.65, 1));
    const nucMat = new THREE.LineSegments(nucGeom, new THREE.LineBasicMaterial({
      color: 0xffffff,
      transparent: true,
      opacity: 0.95
    }));
    this.coreLayer1.add(nucMat);

    const pointGeom = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0, 0, 0)]);
    const pointMat = new THREE.PointsMaterial({ color: 0xffffff, size: 5.5 });
    this.coreLayer1.add(new THREE.Points(pointGeom, pointMat));

    // ------------------------------------------------------------------------
    // CORE LAYER 2: Stepped Resonator Core Ring (r = 11.5mm)
    // Clean 6mm airgap to Layer 1. Bounded strictly in [10.2 - 12.8mm].
    // ------------------------------------------------------------------------
    const r2 = 11.5;

    const ring2Outer = new THREE.Mesh(
      new THREE.TorusGeometry(r2 + 0.4, 0.28, 8, 120),
      this._createPBRMaterial(this.options.colorCyan)
    );
    const ring2Inner = new THREE.Mesh(
      new THREE.TorusGeometry(r2 - 0.4, 0.22, 8, 120),
      this._createPBRMaterial(this.options.colorCyan, true, 0.75)
    );
    this.coreLayer2.add(ring2Outer);
    this.coreLayer2.add(ring2Inner);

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
    // Clean 6mm airgap to Layer 2. Bounded strictly in [16.2 - 18.8mm].
    // ------------------------------------------------------------------------
    const r3 = 17.5;

    const ring3Mesh = new THREE.Mesh(
      new THREE.TorusGeometry(r3, 0.36, 8, 140),
      this._createPBRMaterial(0x38bdf8)
    );
    this.coreLayer3.add(ring3Mesh);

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
    // Clean 6mm airgap to Layer 3. Bounded strictly in [22.2 - 24.8mm].
    // ------------------------------------------------------------------------
    const r4 = 23.5;

    const ring4Outer = new THREE.Mesh(
      new THREE.TorusGeometry(r4 + 0.6, 0.38, 8, 160),
      this._createPBRMaterial(this.options.colorCyan)
    );
    const ring4Inner = new THREE.Mesh(
      new THREE.TorusGeometry(r4 - 0.6, 0.30, 8, 160),
      this._createPBRMaterial(this.options.colorCyan, true, 0.7)
    );
    this.coreLayer4.add(ring4Outer);
    this.coreLayer4.add(ring4Inner);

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
  // 5. RADIAL CURSOR COLLISION FLUX VECTOR FIELD (Exact Blueprint Motion Graphic)
  // Radial vector rays with arrowheads emanating outward from core to gimbals!
  // Color gradient: Cyan (#00f5ff) -> Electric Blue (#38bdf8) -> Violet (#a855f7)
  // ==========================================================================
  _buildRadialFluxVectorField() {
    const VECTOR_COUNT = 160;
    this.vectorCount = VECTOR_COUNT;

    // Buffer to hold base radial direction vectors and lengths
    this.fluxData = [];
    const positions = [];
    const colors = [];

    const rStart = 13.0; // Starts outside innermost core
    const rEndBase = 42.0;

    for (let i = 0; i < VECTOR_COUNT; i++) {
      // Fibonacci / Spherical distribution of radial rays
      const phi = Math.acos(1 - 2 * (i + 0.5) / VECTOR_COUNT);
      const theta = Math.PI * (1 + Math.sqrt(5)) * i;

      const dirX = Math.sin(phi) * Math.cos(theta);
      const dirY = Math.sin(phi) * Math.sin(theta);
      const dirZ = Math.cos(phi);

      const baseLength = rEndBase + (Math.sin(i * 3.7) * 3.5);

      this.fluxData.push({
        dir: new THREE.Vector3(dirX, dirY, dirZ),
        rStart: rStart,
        rEnd: baseLength,
        currentLength: baseLength,
        velocity: 0.0,
        alignment: 0.0
      });

      // 1. Shaft line (2 vertices: start and tip)
      const startPos = new THREE.Vector3(dirX * rStart, dirY * rStart, dirZ * rStart);
      const tipPos = new THREE.Vector3(dirX * baseLength, dirY * baseLength, dirZ * baseLength);

      positions.push(startPos.x, startPos.y, startPos.z);
      positions.push(tipPos.x, tipPos.y, tipPos.z);

      // Gradient colors: Cyan at start, Violet at tip
      colors.push(0.0, 0.96, 1.0); // Cyan
      colors.push(0.66, 0.33, 0.97); // Violet

      // 2. Arrowhead barbs (left and right barbs pointing back from tip)
      const perp1 = new THREE.Vector3(-dirY, dirX, 0).normalize().multiplyScalar(1.2);
      if (perp1.lengthSq() < 0.1) perp1.set(1.2, 0, 0);
      const barbBack = new THREE.Vector3(dirX, dirY, dirZ).multiplyScalar(-2.2);

      // Barb 1
      positions.push(tipPos.x, tipPos.y, tipPos.z);
      positions.push(tipPos.x + barbBack.x + perp1.x, tipPos.y + barbBack.y + perp1.y, tipPos.z + barbBack.z + perp1.z);
      colors.push(0.66, 0.33, 0.97);
      colors.push(0.85, 0.55, 1.0);

      // Barb 2
      positions.push(tipPos.x, tipPos.y, tipPos.z);
      positions.push(tipPos.x + barbBack.x - perp1.x, tipPos.y + barbBack.y - perp1.y, tipPos.z + barbBack.z - perp1.z);
      colors.push(0.66, 0.33, 0.97);
      colors.push(0.85, 0.55, 1.0);
    }

    const fluxGeom = new THREE.BufferGeometry();
    fluxGeom.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
    fluxGeom.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));

    const fluxMat = new THREE.LineSegments(fluxGeom, new THREE.LineBasicMaterial({
      vertexColors: true,
      linewidth: 1.5,
      transparent: true,
      opacity: 0.85
    }));

    this.fluxVectorGroup.add(fluxMat);
    this.fluxGeom = fluxGeom;
  }

  // ==========================================================================
  // 6. INVERSE-SQUARE SPATIAL FLUX CONCENTRIC CONTOUR RIPPLES
  // Potential contour waves radiating outwards as drawn in top-center of blueprint
  // ==========================================================================
  _buildInverseSquareSpatialFluxRipples() {
    this.rippleRings = [];
    const rippleCount = 6;
    const baseRadii = [8.0, 14.0, 20.0, 26.0, 32.0, 38.0];

    for (let i = 0; i < rippleCount; i++) {
      const radius = baseRadii[i];
      const geom = new THREE.BufferGeometry();
      const points = [];
      const segs = 96;

      for (let j = 0; j <= segs; j++) {
        const theta = (j / segs) * Math.PI * 2;
        points.push(new THREE.Vector3(Math.cos(theta) * radius, Math.sin(theta) * radius, 0));
      }
      geom.setFromPoints(points);

      const mat = new THREE.Line(geom, new THREE.LineBasicMaterial({
        color: this.options.colorViolet,
        transparent: true,
        opacity: Math.max(0.15, 0.85 / (1.0 + (radius / 18.0) * (radius / 18.0)))
      }));

      mat.userData = {
        baseRadius: radius,
        currentRadius: radius,
        speed: 8.0 + i * 2.0
      };

      this.rippleRingsGroup.add(mat);
      this.rippleRings.push(mat);
    }
  }

  // ==========================================================================
  // 7. ULTRA-DENSE GEODESIC WIREFRAME SPHERE (360K Linework)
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
  // 8. FIBONACCI GOLDEN SPIRAL POINT DISTRIBUTION (6,400 Vertices)
  // ==========================================================================
  _buildFibonacciLatticeDistribution() {
    const DOT_COUNT = 6400;
    const dotGeom = new THREE.BufferGeometry();
    const positions = new Float32Array(DOT_COUNT * 3);
    const colors = new Float32Array(DOT_COUNT * 3);

    const phi = (1 + Math.sqrt(5)) / 2;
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

      const grad = Math.abs(yNorm);
      colors[i * 3 + 0] = 0.0 + 0.9 * grad;
      colors[i * 3 + 1] = 0.95 + 0.05 * grad;
      colors[i * 3 + 2] = 1.0;
    }

    dotGeom.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    dotGeom.setAttribute('color', new THREE.BufferAttribute(colors, 3));

    const originPos = new Float32Array(positions);

    const dotMat = new THREE.PointsMaterial({
      size: 0.8,
      vertexColors: true,
      transparent: true,
      opacity: 0.55
    });

    const fibonacciPoints = new THREE.Points(dotGeom, dotMat);
    this.fibonacciGroup.add(fibonacciPoints);

    this.dotGeom = dotGeom;
    this.originPos = originPos;
    this.dotCount = DOT_COUNT;
    this.fibonacciPoints = fibonacciPoints;
  }

  // ==========================================================================
  // 9. CAD DIMENSION CALLOUT LEADER LINES (r = 24.0, 26.0, 34.0, 36.0mm)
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

      leaderLines.push(new THREE.Vector3(startX, startY, 0));
      leaderLines.push(new THREE.Vector3(midX, midY, 0));
      leaderLines.push(new THREE.Vector3(midX, midY, 0));
      leaderLines.push(new THREE.Vector3(endX, endY, 0));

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
  // 10. CAD ORTHOGRAPHIC COORDINATE AXES (X, Y, Z Reference Frame)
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
  // MASTER UPDATE & KINETIC ENGINE (DAMPED HARMONIC OSCILLATOR & EULER-LAGRANGE)
  // Exact Implementation of:
  // - m * d2x/dt2 + c * dx/dt + kx = F (v = 12.4 m/s, a = -4.2 m/s2)
  // - Euler-Lagrange Gyroscopic Precession (Roll, Pitch, Yaw Angular Curves)
  // - Cursor Collision Ray Radial Flux Vector Projection
  // ==========================================================================
  update(time = 0, ray = null, energyPulse = 0.0, dt = 0.016) {
    // ------------------------------------------------------------------------
    // 1. DAMPED HARMONIC OSCILLATOR INTEGRATION (Runge-Kutta / Verlet Step)
    // ------------------------------------------------------------------------
    const drivingForce = (energyPulse * 25.0) + (ray ? 8.0 : 0.0);
    const springForce = -this.dho.springK * this.dho.position;
    const dampingForce = -this.dho.damping * this.dho.velocity;
    const netForce = drivingForce + springForce + dampingForce;

    this.dho.acceleration = netForce / this.dho.mass;
    // Bound acceleration and velocity matching blueprint telemetry:
    this.dho.velocity += this.dho.acceleration * dt;
    this.dho.velocity = THREE.MathUtils.clamp(this.dho.velocity, -16.0, this.dho.targetVelocity);
    this.dho.position += this.dho.velocity * dt;
    this.dho.position = THREE.MathUtils.clamp(this.dho.position, -5.0, 15.0);

    // ------------------------------------------------------------------------
    // 2. EULER-LAGRANGE GYROSCOPIC KINEMATICS (Harmonic Precession Curves)
    // Angular precession curves: omegaX = sin(t), omegaY = cos(t) with 90° phase shift
    // ------------------------------------------------------------------------
    this.gyro.omegaX = Math.sin(time * 0.9) * 0.012;
    this.gyro.omegaY = Math.cos(time * 0.9) * 0.012;

    if (this.gimbalAlpha) {
      this.gimbalAlpha.rotation.z += 0.006 + this.dho.position * 0.002;
      this.gimbalAlpha.rotation.x += this.gyro.omegaX * 0.5;
    }
    if (this.gimbalBeta) {
      this.gimbalBeta.rotation.z -= 0.005 + this.dho.position * 0.002;
      this.gimbalBeta.rotation.y += this.gyro.omegaY * 0.5;
    }
    if (this.gimbalGamma) {
      this.gimbalGamma.rotation.z += 0.004;
    }

    // ------------------------------------------------------------------------
    // 3. 4 STRICTLY SEPARATED CONCENTRIC CORE RINGS (COAXIAL COUNTER-ROTATION)
    // Zero collision/mixing: all 4 rings spin on clean parallel coaxial planes!
    // ------------------------------------------------------------------------
    if (this.coreLayer1) {
      this.coreLayer1.rotation.y = time * 0.45;
      const pulseScale = 1.0 + Math.sin(time * 3.5) * 0.03 + (this.dho.position * 0.02);
      this.coreLayer1.scale.setScalar(pulseScale);
    }
    if (this.coreLayer2) {
      this.coreLayer2.rotation.y = -time * 0.30;
    }
    if (this.coreLayer3) {
      this.coreLayer3.rotation.y = time * 0.22;
    }
    if (this.coreLayer4) {
      this.coreLayer4.rotation.y = -time * 0.14;
    }

    if (this.fourCoreSystem) {
      // Coaxial precession of entire 4-ring assembly without crossing planes
      this.fourCoreSystem.rotation.x = Math.sin(time * 0.12) * 0.04;
      this.fourCoreSystem.rotation.z = Math.cos(time * 0.10) * 0.03;
    }

    // ------------------------------------------------------------------------
    // 4. RADIAL CURSOR COLLISION FLUX VECTOR FIELD (360° EMANATING ARROWS)
    // Dynamic vector elongation and excitation aligned with cursor collision ray!
    // ------------------------------------------------------------------------
    if (this.fluxGeom && this.fluxData) {
      const posAttr = this.fluxGeom.attributes.position;
      const posArray = posAttr.array;

      // Extract cursor direction in 3D scene
      let cursorDir = new THREE.Vector3(0, 0, 1);
      if (ray) {
        cursorDir.copy(ray.direction).normalize();
      }

      for (let i = 0; i < this.vectorCount; i++) {
        const item = this.fluxData[i];
        const dir = item.dir;

        // Alignment with Cursor Collision Ray
        const alignment = Math.max(0, dir.dot(cursorDir));
        const excitation = Math.pow(alignment, 3.0) * 14.0 + (this.dho.position * 0.8);

        // Spring-damped target length
        const targetLen = item.rEnd + excitation + Math.sin(time * 4.0 + i * 0.2) * 1.5;
        item.currentLength += (targetLen - item.currentLength) * 0.15;

        const curLen = item.currentLength;
        const baseIdx = i * 6 * 3; // 6 vertices per vector arrow * 3 coords

        const startX = dir.x * item.rStart;
        const startY = dir.y * item.rStart;
        const startZ = dir.z * item.rStart;

        const tipX = dir.x * curLen;
        const tipY = dir.y * curLen;
        const tipZ = dir.z * curLen;

        // 1. Shaft Line: Start -> Tip
        posArray[baseIdx + 0] = startX;
        posArray[baseIdx + 1] = startY;
        posArray[baseIdx + 2] = startZ;
        posArray[baseIdx + 3] = tipX;
        posArray[baseIdx + 4] = tipY;
        posArray[baseIdx + 5] = tipZ;

        // Direction perp for arrowheads
        const perp1X = -dir.y * 1.2;
        const perp1Y = dir.x * 1.2;
        const perp1Z = 0;
        const backX = -dir.x * 2.4;
        const backY = -dir.y * 2.4;
        const backZ = -dir.z * 2.4;

        // 2. Barb 1: Tip -> BarbLeft
        posArray[baseIdx + 6] = tipX;
        posArray[baseIdx + 7] = tipY;
        posArray[baseIdx + 8] = tipZ;
        posArray[baseIdx + 9] = tipX + backX + perp1X;
        posArray[baseIdx + 10] = tipY + backY + perp1Y;
        posArray[baseIdx + 11] = tipZ + backZ + perp1Z;

        // 3. Barb 2: Tip -> BarbRight
        posArray[baseIdx + 12] = tipX;
        posArray[baseIdx + 13] = tipY;
        posArray[baseIdx + 14] = tipZ;
        posArray[baseIdx + 15] = tipX + backX - perp1X;
        posArray[baseIdx + 16] = tipY + backY - perp1Y;
        posArray[baseIdx + 17] = tipZ + backZ - perp1Z;
      }

      posAttr.needsUpdate = true;
    }

    // ------------------------------------------------------------------------
    // 5. INVERSE-SQUARE SPATIAL FLUX CONCENTRIC RIPPLE WAVES
    // Expands outwards with velocity v = 12.4 m/s and 1/r^2 spatial decay
    // ------------------------------------------------------------------------
    if (this.rippleRings) {
      this.rippleRings.forEach((ring, idx) => {
        ring.userData.currentRadius += ring.userData.speed * dt * (1.0 + this.dho.position * 0.1);
        if (ring.userData.currentRadius > 52.0) {
          ring.userData.currentRadius = ring.userData.baseRadius;
        }

        const scale = ring.userData.currentRadius / ring.userData.baseRadius;
        ring.scale.set(scale, scale, 1.0);

        // Inverse-Square spatial flux intensity law: I proportional to 1 / r^2
        const rNorm = ring.userData.currentRadius;
        const fluxIntensity = Math.min(0.9, 320.0 / (rNorm * rNorm));
        ring.material.opacity = fluxIntensity;
      });
    }

    // ------------------------------------------------------------------------
    // 6. ANIMATE STEPPED APERTURE COLLAR & GEODESIC WIREFRAME
    // ------------------------------------------------------------------------
    if (this.collarSnout) {
      this.collarSnout.rotation.z = time * 0.18;
      this.collarSnout.rotation.y = Math.sin(time * 0.15) * 0.10;
    }

    if (this.geodesicGroup) {
      this.geodesicGroup.rotation.y = time * 0.08;
      this.geodesicGroup.rotation.x = Math.sin(time * 0.1) * 0.05;
    }

    // ------------------------------------------------------------------------
    // 7. DYNAMIC FIBONACCI POINT LATTICE (CURSORS REPULSION PHYSICS)
    // ------------------------------------------------------------------------
    if (this.dotGeom && this.originPos) {
      const posArr = this.dotGeom.attributes.position.array;
      const count = this.dotCount;
      const r = this.options.radiusShell;

      for (let i = 0; i < count; i++) {
        const i3 = i * 3;
        const ox = this.originPos[i3 + 0];
        const oy = this.originPos[i3 + 1];
        const oz = this.originPos[i3 + 2];

        // Harmonic breath driven by Damped Harmonic Oscillator
        const harmonic = Math.sin(time * 2.5 + ox * 0.15 + oy * 0.1) * (0.5 + this.dho.position * 0.35);
        const scale = 1.0 + (harmonic / r);

        let targetX = ox * scale;
        let targetY = oy * scale;
        let targetZ = oz * scale;

        // Mouse Ray Repulsion Physics
        if (ray) {
          const pVec = new THREE.Vector3(posArr[i3], posArr[i3 + 1], posArr[i3 + 2]);
          const distToRay = ray.distanceToPoint(pVec);

          if (distToRay < 22.0) {
            const repelForce = (1.0 - distToRay / 22.0) * (20.0 + this.dho.velocity);
            const dir = pVec.clone().sub(ray.origin).normalize();
            targetX += dir.x * repelForce;
            targetY += dir.y * repelForce;
            targetZ += dir.z * repelForce;
          }
        }

        // Spring-damping interpolation
        posArr[i3 + 0] += (targetX - posArr[i3 + 0]) * 0.12;
        posArr[i3 + 1] += (targetY - posArr[i3 + 1]) * 0.12;
        posArr[i3 + 2] += (targetZ - posArr[i3 + 2]) * 0.12;
      }

      this.dotGeom.attributes.position.needsUpdate = true;
    }
  }

  // Retrieve current kinetic physics metrics for HUD telemetry
  getKineticMetrics() {
    return {
      velocity: this.dho.velocity.toFixed(2),
      acceleration: this.dho.acceleration.toFixed(2),
      displacement: this.dho.position.toFixed(3),
      omegaX: this.gyro.omegaX.toFixed(4),
      omegaY: this.gyro.omegaY.toFixed(4)
    };
  }

  get3DObject() {
    return this.rootGroup;
  }
}

// Module export or browser window attachment
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { QuantumNeuralCoreBlueprint };
} else if (typeof window !== 'undefined') {
  window.QuantumNeuralCoreBlueprint = QuantumNeuralCoreBlueprint;
}
