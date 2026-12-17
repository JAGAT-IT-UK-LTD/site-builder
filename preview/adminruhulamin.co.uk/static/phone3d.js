// Hero: a real-time 3D phone showing screenshots of our own live products.
// Drag sideways to turn it (vertical swipes still scroll the page), tap to switch product.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const host = document.getElementById('phone3d');
const products = JSON.parse(host.dataset.products);
const caption = document.querySelector('.nowshowing');
const pickers = document.querySelectorAll('[data-pick]');
const posterImg = host.querySelector('.poster img');
const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
let current = 0;

function setCaption(i) {
  const p = products[i];
  caption.innerHTML = `Our own live product: <a href="${p.url}" rel="noopener">${p.name}</a>. Drag to turn the phone.`;
  pickers.forEach(b => b.setAttribute('aria-pressed', String(+b.dataset.pick === i)));
}

let show = i => { current = i; posterImg.src = products[i].img; posterImg.alt = products[i].name + ' on a phone'; setCaption(i); };
pickers.forEach(b => b.addEventListener('click', () => show(+b.dataset.pick)));

let renderer;
try {
  renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' });
} catch (e) { renderer = null; }

if (renderer) {
  const small = window.innerWidth < 700;
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, small ? 1.5 : 1.75));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  host.prepend(renderer.domElement);

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;

  const camera = new THREE.PerspectiveCamera(26, 1, 0.1, 100);
  camera.position.set(0, 0.15, 21);

  // Phone body: rounded rectangle, extruded with a bevel.
  const W = 3.9, H = 8.2, R = 0.62, D = 0.34;
  function rounded(w, h, r) {
    const s = new THREE.Shape(), x = -w / 2, y = -h / 2;
    s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r);
    s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r);
    s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
    return s;
  }
  const phone = new THREE.Group();
  const bodyGeo = new THREE.ExtrudeGeometry(rounded(W, H, R), { depth: D, bevelEnabled: true, bevelThickness: 0.09, bevelSize: 0.09, bevelSegments: 5, curveSegments: 18 });
  bodyGeo.translate(0, 0, -D / 2);
  const bodyMat = new THREE.MeshPhysicalMaterial({ color: 0x232325, metalness: 0.75, roughness: 0.32, clearcoat: 0.7, clearcoatRoughness: 0.25 });
  phone.add(new THREE.Mesh(bodyGeo, bodyMat));

  // Screen: inset rounded rectangle, UVs mapped 0..1 so the screenshot fills it.
  const SW = W - 0.26, SH = H - 0.26;
  const scrGeo = new THREE.ShapeGeometry(rounded(SW, SH, R - 0.1), 18);
  const pos = scrGeo.attributes.position, uv = scrGeo.attributes.uv;
  for (let i = 0; i < pos.count; i++) uv.setXY(i, (pos.getX(i) + SW / 2) / SW, (pos.getY(i) + SH / 2) / SH);
  const scrMat = new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false });
  const screen = new THREE.Mesh(scrGeo, scrMat);
  screen.position.z = D / 2 + 0.091;
  phone.add(screen);
  // Glass: a faint reflective layer over the screen.
  const glass = new THREE.Mesh(scrGeo, new THREE.MeshPhysicalMaterial({ transparent: true, opacity: 0.12, roughness: 0.05, metalness: 0, clearcoat: 1, color: 0xffffff }));
  glass.position.z = screen.position.z + 0.004;
  phone.add(glass);
  // Camera island at the top of the screen.
  const island = new THREE.Mesh(new THREE.ShapeGeometry(rounded(1.05, 0.3, 0.15), 10), new THREE.MeshBasicMaterial({ color: 0x050505 }));
  island.position.set(0, SH / 2 - 0.34, screen.position.z + 0.006);
  phone.add(island);
  // Side buttons.
  const btnMat = new THREE.MeshStandardMaterial({ color: 0x2b2b2e, metalness: 0.8, roughness: 0.3 });
  [[W / 2 + 0.1, 1.6, 1.1], [-W / 2 - 0.1, 2.1, 0.7], [-W / 2 - 0.1, 1.1, 0.7]].forEach(([x, y, h]) => {
    const b = new THREE.Mesh(new THREE.BoxGeometry(0.08, h, 0.16), btnMat); b.position.set(x, y, 0); phone.add(b);
  });
  // Back: camera block with three lenses and a small orange mark.
  const back = new THREE.Group();
  const block = new THREE.Mesh(new THREE.ExtrudeGeometry(rounded(1.7, 1.7, 0.42), { depth: 0.08, bevelEnabled: true, bevelThickness: 0.03, bevelSize: 0.03, bevelSegments: 3 }), bodyMat);
  block.position.set(-W / 2 + 1.25, H / 2 - 1.25, 0);
  back.add(block);
  const lensMat = new THREE.MeshPhysicalMaterial({ color: 0x0a0a0c, metalness: 0.2, roughness: 0.05, clearcoat: 1 });
  const ringMat = new THREE.MeshStandardMaterial({ color: 0x3a3a3d, metalness: 0.9, roughness: 0.25 });
  [[-0.38, 0.38], [-0.38, -0.38], [0.4, 0]].forEach(([x, y]) => {
    const ring = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.34, 0.12, 32), ringMat); ring.rotation.x = Math.PI / 2;
    ring.position.set(block.position.x + x, block.position.y + y, 0.14); back.add(ring);
    const lens = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.24, 0.13, 32), lensMat); lens.rotation.x = Math.PI / 2;
    lens.position.set(block.position.x + x, block.position.y + y, 0.15); back.add(lens);
  });
  const mark = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 0.5), new THREE.MeshBasicMaterial({ color: 0xfe7141 }));
  mark.position.set(0, -0.4, 0.005); back.add(mark);
  back.rotation.y = Math.PI;
  back.position.z = -D / 2 - 0.09;
  phone.add(back);
  scene.add(phone);

  // Soft floor shadow (a blurred ellipse drawn once).
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const g = c.getContext('2d'); const grd = g.createRadialGradient(64, 64, 4, 64, 64, 62);
  grd.addColorStop(0, 'rgba(0,0,0,0.32)'); grd.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = grd; g.fillRect(0, 0, 128, 128);
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(6, 1.3), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
  shadow.position.set(0, -H / 2 - 0.7, -0.5);
  scene.add(shadow);

  // Textures, loaded as needed, cropped to the screen shape.
  const loader = new THREE.TextureLoader();
  const cache = new Map();
  function tex(i) {
    if (cache.has(i)) return cache.get(i);
    const p = new Promise(res => loader.load(products[i].img, t => {
      t.colorSpace = THREE.SRGBColorSpace;
      t.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy());
      const ia = t.image.height / t.image.width, sa = SH / SW;
      if (ia < sa) { t.repeat.set(ia / sa, 1); t.offset.set((1 - ia / sa) / 2, 0); }
      else { t.repeat.set(1, sa / ia); t.offset.set(0, 1 - sa / ia); }
      res(t);
    }, undefined, () => res(null)));
    cache.set(i, p);
    return p;
  }

  // Motion state.
  let spin = 0, spinFrom = 0, spinTo = 0, spinT = 1, pendingSwap = -1;
  let dragY = 0, dragVel = 0, dragging = false;
  const clock = new THREE.Clock();
  let visible = true, running = false;

  show = async i => {
    if (i === current && scrMat.map) return;
    current = i; setCaption(i);
    const t = await tex(i);
    if (current !== i) return;
    if (reduced || !scrMat.map) { scrMat.map = t; scrMat.needsUpdate = true; return; }
    pendingSwap = i; spinFrom = spin; spinTo = spin + Math.PI * 2; spinT = 0; kick();
  };

  // Pointer: sideways drag turns the phone, a short tap switches product.
  let sx = 0, sy = 0, st = 0, lastX = 0, axis = '';
  host.addEventListener('pointerdown', e => { sx = lastX = e.clientX; sy = e.clientY; st = performance.now(); axis = ''; dragging = true; dragVel = 0; kick(); });
  host.addEventListener('pointermove', e => {
    if (!dragging) return;
    const dx = e.clientX - sx, dy = e.clientY - sy;
    if (!axis && (Math.abs(dx) > 6 || Math.abs(dy) > 6)) { axis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y'; if (axis === 'x') host.setPointerCapture(e.pointerId); }
    if (axis === 'x') { const step = (e.clientX - lastX) * 0.012; dragY += step; dragVel = step; lastX = e.clientX; }
  });
  const end = e => {
    if (!dragging) return; dragging = false;
    if (!axis && performance.now() - st < 350) show((current + 1) % products.length);
  };
  host.addEventListener('pointerup', end); host.addEventListener('pointercancel', () => { dragging = false; });

  function resize() {
    const w = host.clientWidth, h = host.clientHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    // Fit the whole phone with margin whatever the box shape.
    const fitH = (H + 1.4) / 2 / Math.tan(THREE.MathUtils.degToRad(camera.fov / 2));
    const fitW = (W + 3.2) / 2 / Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) / camera.aspect;
    camera.position.z = Math.max(fitH, fitW);
    camera.updateProjectionMatrix();
  }
  new ResizeObserver(resize).observe(host);
  resize();

  const ease = t => 1 - Math.pow(1 - t, 3);
  function frame() {
    if (!visible || document.hidden) { running = false; return; }
    const dt = Math.min(clock.getDelta(), 0.05), t = clock.elapsedTime;
    if (spinT < 1) {
      spinT = Math.min(1, spinT + dt / 1.1);
      spin = spinFrom + (spinTo - spinFrom) * ease(spinT);
      if (pendingSwap >= 0 && spinT > 0.35) { tex(pendingSwap).then(tx => { scrMat.map = tx; scrMat.needsUpdate = true; }); pendingSwap = -1; }
    }
    if (!dragging) { dragVel *= 0.92; dragY += dragVel; dragY *= 0.965; }
    const idle = reduced ? 0 : Math.sin(t * 0.55) * 0.42;
    phone.rotation.y = idle + dragY + spin;
    phone.rotation.x = reduced ? 0 : -0.06 + Math.sin(t * 0.4) * 0.04;
    phone.position.y = reduced ? 0 : Math.sin(t * 0.8) * 0.12;
    renderer.render(scene, camera);
    requestAnimationFrame(frame);
  }
  function kick() { if (!running && visible && !document.hidden) { running = true; clock.getDelta(); requestAnimationFrame(frame); } }

  new IntersectionObserver(es => { visible = es[0].isIntersecting; kick(); }).observe(host);
  document.addEventListener('visibilitychange', kick);

  tex(0).then(t => {
    scrMat.map = t; scrMat.needsUpdate = true;
    renderer.render(scene, camera);
    host.classList.add('ready');
    kick();
    // Warm the other screens once the page is idle.
    (window.requestIdleCallback || setTimeout)(() => products.forEach((_, i) => tex(i)));
  });
}
