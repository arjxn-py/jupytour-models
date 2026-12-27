import { cp, mkdir, readdir, readFile, rm, writeFile } from 'node:fs/promises';

import { NodeIO, getBounds } from '@gltf-transform/core';
import { ALL_EXTENSIONS, EXTMeshoptCompression } from '@gltf-transform/extensions';
import { dedup, flatten, join, meshopt, prune, textureCompress, weld } from '@gltf-transform/functions';
import { MeshoptDecoder, MeshoptEncoder } from 'meshoptimizer';
import sharp from 'sharp';

const SITE = 'site';
const LICENSES = ['CC0', 'CC BY 4.0'];
const BIGGEST = 3_000_000;
const MARGIN = 4;

await Promise.all([MeshoptDecoder.ready, MeshoptEncoder.ready]);
const io = new NodeIO()
  .registerExtensions(ALL_EXTENSIONS)
  .registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });

function check({ name, lng, lat, license, author, source }) {
  const problems = [
    [name, 'a name'],
    [Math.abs(lng) <= 180 && Math.abs(lat) <= 90, 'lng and lat'],
    [LICENSES.includes(license), `a license, ${LICENSES.join(' or ')}`],
    [author, 'an author'],
    [source, 'a source']
  ].flatMap(([ok, what]) => (ok ? [] : [what]));
  if (problems.length) {
    throw new Error(`model.json needs ${problems.join(', ')}`);
  }
}

function corners(document) {
  const points = [];
  for (const node of document.getRoot().listNodes()) {
    const matrix = node.getWorldMatrix();
    for (const primitive of node.getMesh()?.listPrimitives() ?? []) {
      const position = primitive.getAttribute('POSITION');
      for (let i = 0; i < position.getCount(); i++) {
        const [x, y, z] = position.getElement(i, []);
        const along = row => matrix[row] * x + matrix[row + 4] * y + matrix[row + 8] * z + matrix[row + 12];
        for (let side = 0; side < 8; side++) {
          const angle = (side * Math.PI) / 4;
          points.push([along(0) + MARGIN * Math.cos(angle), MARGIN * Math.sin(angle) - along(2)].map(Math.round));
        }
      }
    }
  }
  return points;
}

function outline(points) {
  const sorted = [...new Map(points.map(point => [`${point}`, point])).values()].sort(
    (a, b) => a[0] - b[0] || a[1] - b[1]
  );
  const turn = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
  const half = list => {
    const hull = [];
    for (const point of list) {
      while (hull.length > 1 && turn(hull.at(-2), hull.at(-1), point) <= 0) {
        hull.pop();
      }
      hull.push(point);
    }
    return hull.slice(0, -1);
  };
  return [...half(sorted), ...half(sorted.reverse())];
}

async function shrink(document) {
  const packed = document.getRoot().listExtensionsUsed().some(used => used instanceof EXTMeshoptCompression);
  if (!packed) {
    await document.transform(
      dedup(),
      flatten(),
      join(),
      weld(),
      prune(),
      textureCompress({ encoder: sharp, targetFormat: 'webp', resize: [1024, 1024] }),
      meshopt({ encoder: MeshoptEncoder })
    );
  }
}

async function build(slug) {
  const about = JSON.parse(await readFile(`models/${slug}/model.json`));
  check(about);
  const document = await io.read(`models/${slug}/model.glb`);
  const { min, max } = getBounds(document.getRoot().listScenes()[0]);
  const footprint = outline(corners(document));
  await shrink(document);
  const file = await io.writeBinary(document);
  if (file.length > BIGGEST) {
    throw new Error(`the model is ${(file.length / 1e6).toFixed(1)} MB, and the limit is ${BIGGEST / 1e6} MB`);
  }
  await writeFile(`${SITE}/${slug}.glb`, file);
  console.log(`${slug}: ${Math.round(max[1])} m high, ${(file.length / 1e6).toFixed(2)} MB`);
  return { height: Math.round(max[1]), ...about, footprint, model: `${slug}.glb` };
}

await rm(SITE, { recursive: true, force: true });
await mkdir(SITE);
await cp('viewer', SITE, { recursive: true });
const slugs = (await readdir('models')).filter(name => !name.startsWith('.')).sort();
const built = await Promise.allSettled(slugs.map(build));
const failed = built.flatMap(({ reason }, i) => (reason ? [`${slugs[i]}: ${reason.message}`] : []));
if (failed.length) {
  console.error(failed.join('\n'));
  process.exit(1);
}
await writeFile(`${SITE}/models.json`, JSON.stringify(built.map(({ value }) => value)));
