import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const ZOOM = 17;
const TILES = 2 ** ZOOM;
const EQUATOR = 40_075_017;

const main = document.querySelector('main');
const renderer = new THREE.WebGLRenderer({ canvas: document.querySelector('canvas'), alpha: true, antialias: true });
const camera = new THREE.PerspectiveCamera(40, 1, 1, 20_000);
const controls = new OrbitControls(camera, renderer.domElement);
const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);

function ground({ lng, lat }) {
  const sin = Math.sin((lat * Math.PI) / 180);
  const x = ((lng + 180) / 360) * TILES;
  const y = (0.5 - Math.log((1 + sin) / (1 - sin)) / (4 * Math.PI)) * TILES;
  const size = (EQUATOR * Math.cos((lat * Math.PI) / 180)) / TILES;
  const group = new THREE.Group();
  for (let column = Math.floor(x) - 2; column <= x + 2; column++) {
    for (let row = Math.floor(y) - 2; row <= y + 2; row++) {
      const material = new THREE.MeshBasicMaterial({ color: '#e8e4dc' });
      const tile = new THREE.Mesh(new THREE.PlaneGeometry(size, size), material);
      new THREE.TextureLoader().load(`https://tile.openstreetmap.org/${ZOOM}/${column}/${row}.png`, map => {
        map.colorSpace = THREE.SRGBColorSpace;
        material.setValues({ map, color: '#fff' });
        material.needsUpdate = true;
      });
      tile.rotation.x = -Math.PI / 2;
      tile.position.set((column + 0.5 - x) * size, -0.2, (row + 0.5 - y) * size);
      group.add(tile);
    }
  }
  return group;
}

async function show(model) {
  const { scene: building } = await loader.loadAsync(model.model);
  const scene = new THREE.Scene();
  const sun = new THREE.DirectionalLight('#fff', 2);
  sun.position.set(-1, 1.6, 1.2);
  const sky = new THREE.DirectionalLight('#cfe0ff', 1.6);
  sky.position.set(1, 0.6, -0.5);
  scene.add(building, ground(model), sun, sky, new THREE.AmbientLight('#fff', 1.1));

  const box = new THREE.Box3().setFromObject(building);
  const reach = box.getSize(new THREE.Vector3()).length() * 1.3;
  const from = (Number(new URLSearchParams(location.search).get('from') ?? 200) * Math.PI) / 180;
  controls.target.set(0, box.max.y / 2, 0);
  camera.position.set(Math.sin(from) * reach, box.max.y / 2 + reach * 0.3, -Math.cos(from) * reach);
  renderer.setAnimationLoop(() => {
    const { clientWidth, clientHeight } = main;
    renderer.setPixelRatio(devicePixelRatio);
    renderer.setSize(clientWidth, clientHeight);
    camera.aspect = clientWidth / clientHeight;
    camera.updateProjectionMatrix();
    controls.update();
    renderer.render(scene, camera);
  });
}

const models = await (await fetch('models.json')).json();
const wanted = new URLSearchParams(location.search).get('model');
const current = models.find(({ model }) => model === `${wanted}.glb`) ?? models[0];
document.querySelector('ul').append(
  ...models.map(model => {
    const item = document.createElement('li');
    const link = document.createElement('a');
    link.textContent = model.name;
    link.href = `?model=${model.model.replace('.glb', '')}`;
    link.ariaCurrent = model === current ? 'page' : null;
    item.append(link);
    return item;
  })
);
const { name, height, author, license, source } = current;
const credit = document.createElement('a');
credit.href = source;
credit.textContent = author;
document.querySelector('p').append(`${name}, ${height} m. Made by `, credit, `, ${license}.`);
await show(current);
