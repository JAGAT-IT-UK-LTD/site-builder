// Home 3D section: the real glTF car from the showroom demo, turning on its own.
// It loads when the section comes near. Touch "Touch to turn and zoom" to take control,
// so the page never traps a scrolling thumb.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const host = document.getElementById('car3d');
const go = host.querySelector('.go');
const bar = host.querySelector('.load');
const hint = host.querySelector('.hint');
const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const MODEL = '/demos/car/assets/car.glb';
let started = false;

function start() {
  if (started) return; started = true;
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'low-power' }); } catch (e) { go.textContent = 'Open the 3D showroom'; go.onclick = () => location.href = '/demos/car/'; return; }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.15;
  renderer.setClearColor(0x1a1a1a, 1);
  host.prepend(renderer.domElement);
  renderer.domElement.style.pointerEvents = 'none';

  const scene = new THREE.Scene();
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
  const camera = new THREE.PerspectiveCamera(32, 1, 0.05, 100);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true; controls.dampingFactor = 0.07; controls.enablePan = false;
  controls.minDistance = 0.5; controls.maxDistance = 14;
  controls.minPolarAngle = 0.15; controls.maxPolarAngle = 1.5;
  controls.autoRotate = !reduced; controls.autoRotateSpeed = 0.8;
  controls.enabled = false;

  function frameCar() {
    const w = host.clientWidth, h = host.clientHeight;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
  }
  const aim = new THREE.Vector3(0, 0.5, 0);
  function home() {
    const aspect = host.clientWidth / Math.max(host.clientHeight, 1);
    const k = aspect < 0.8 ? 1.5 : aspect < 1.2 ? 1.15 : 0.85;
    camera.position.set(aim.x + 4.4 * k, aim.y + 1.1 * k, aim.z + 5.2 * k);
    controls.target.copy(aim);
  }
  new ResizeObserver(frameCar).observe(host); frameCar(); home();

  let visible = true, running = false;
  const loop = () => {
    if (!visible || document.hidden) { running = false; return; }
    controls.update(); renderer.render(scene, camera); requestAnimationFrame(loop);
  };
  const kick = () => { if (!running && visible && !document.hidden) { running = true; requestAnimationFrame(loop); } };
  new IntersectionObserver(es => { visible = es[0].isIntersecting; kick(); }).observe(host);
  document.addEventListener('visibilitychange', kick);

  const loader = new GLTFLoader(); loader.setMeshoptDecoder(MeshoptDecoder);
  const onLoad = gltf => {
    const car = gltf.scene, box = new THREE.Box3().setFromObject(car);
    const size = box.getSize(new THREE.Vector3()), mid = box.getCenter(new THREE.Vector3());
    const s = 4.6 / Math.max(size.x, size.z);
    car.scale.setScalar(s); car.position.set(-mid.x * s, -box.min.y * s, -mid.z * s);
    scene.add(car);
    // Aim at the body itself: the file holds parts that stretch the overall box.
    car.updateMatrixWorld(true);
    const body = new THREE.Box3();
    car.traverse(o => { if (o.isMesh && /^(Body|Wheel)/.test(o.name || '')) body.expandByObject(o); });
    if (!body.isEmpty()) { aim.copy(body.getCenter(new THREE.Vector3())); home(); }
    window.__carBox = [body.min.toArray(), body.max.toArray()];
    bar.style.width = '100%'; setTimeout(() => { bar.style.opacity = '0'; }, 300);
    host.classList.add('ready'); kick();
  };
  const onErr = () => { hint.textContent = 'The 3D car could not load here. Open the full showroom instead.'; go.textContent = 'Open the 3D showroom'; go.onclick = () => location.href = '/demos/car/'; };
  (async () => {
    try {
      const res = await fetch(MODEL + '.gz'); if (!res.ok) throw new Error(res.status);
      let buf = await res.arrayBuffer(); const hd = new Uint8Array(buf.slice(0, 2));
      if (hd[0] === 0x1f && hd[1] === 0x8b) {
        if (!('DecompressionStream' in window)) throw new Error('no gzip');
        buf = await new Response(new Response(buf).body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
      }
      bar.style.width = '80%';
      loader.parse(buf, '/demos/car/assets/', onLoad, onErr);
    } catch (e) {
      loader.load(MODEL, onLoad, x => { if (x.total) bar.style.width = Math.round(x.loaded / x.total * 100) + '%'; }, onErr);
    }
  })();

  // Take control on request; give it back with the same button.
  go.addEventListener('click', () => {
    const on = !controls.enabled;
    controls.enabled = on;
    renderer.domElement.style.pointerEvents = on ? 'auto' : 'none';
    host.classList.toggle('live', on);
    go.textContent = on ? 'Done' : 'Touch to turn and zoom';
    hint.textContent = on ? 'Drag to turn. Pinch, scroll or use + and − to zoom.' : 'Real glTF model, live in your browser';
    controls.autoRotate = !on && !reduced;
    kick();
  });
  host.querySelectorAll('[data-z]').forEach(b => b.addEventListener('click', () => {
    const dir = camera.position.clone().sub(controls.target);
    const len = THREE.MathUtils.clamp(dir.length() * (b.dataset.z === 'in' ? 0.72 : 1.38), controls.minDistance, controls.maxDistance);
    camera.position.copy(controls.target).add(dir.setLength(len)); kick();
  }));
}

// Load when the section is close, or at once if the visitor asks.
const conn = navigator.connection || {};
const slow = conn.saveData || /(^|-)2g$/.test(conn.effectiveType || '');
if (slow) {
  go.textContent = 'Load the 3D car (1.2 MB)';
  go.addEventListener('click', start, { once: true });
} else {
  const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); start(); } }, { rootMargin: '600px 0px' });
  io.observe(host);
}
