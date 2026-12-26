# Jupytour models

3D models of famous places, made for [Jupytour](https://github.com/arjxn-py/jupytour).

**[Look at the models](https://arjxn-py.github.io/jupytour-models/)**

![Hawa Mahal, the Eiffel Tower, the Taj Mahal and Jal Mahal](models.jpg)

Map © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors

## Add a model

Is a place you know missing, or does a model look wrong? You can fix that, even if you have never made a 3D model.

### With a coding agent

Paste this into Claude Code, Codex or any other coding agent:

```text
Help me make a 3D model of a famous place for Jupytour.
Fork and clone https://github.com/arjxn-py/jupytour-models, then read AGENTS.md and follow it.
Ask me which place I want, and show me the model before you open a pull request.
```

### By hand

Make a folder in `models` with two files:

- `model.glb` is the 3D model, in metres. The middle of the building is at 0, 0, 0 on the ground. X is east, Y is up and Z is south.
- `model.json` says what it is:

```json
{
  "name": "Hawa Mahal",
  "lng": 75.826967,
  "lat": 26.923886,
  "license": "CC0",
  "author": "Your name",
  "source": "https://a-link-to-you-or-to-the-original"
}
```

You need [Node.js](https://nodejs.org) and [pnpm](https://pnpm.io/installation) to see it on the map:

```bash
pnpm install
pnpm start
```

Open `http://localhost:8642/?model=<folder>`. If it stands right, open a pull request. It goes online when it is merged.

A model can be at most 3 MB after `pnpm start` has packed it. The license must be CC0 or CC BY 4.0. Please don't add models from other sites unless their page clearly says so.

## Where the models are from

Most are from the [3D Model Repository](https://3dmr.eu), and nearly all of those are by [Yannick Simon](https://github.com/ysimonx/3dmr-landmarks). The author, the source and the license of each model are in its `model.json`.

## Use them somewhere else

The list of all models is at `https://arjxn-py.github.io/jupytour-models/models.json`. The files need a loader that knows `EXT_meshopt_compression`, such as the one in three.js.

## License

The code is [BSD 3-Clause](LICENSE). Each model has its own license.
