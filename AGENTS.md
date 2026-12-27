# Make a model for Jupytour

A model is one folder in `models`. When it is merged, it goes online at `https://arjxn-py.github.io/jupytour-models/?model=<folder>`.

## Steps

1. Ask the person which place they want. Check that it is not in `models` yet, and that no other model is within 70 m.
2. Look up the shape and the sizes, as described below.
3. Write `models/<folder>/make.py` and `models/<folder>/model.json`. Use lowercase letters and hyphens in the name.
4. Run the script, look at the model from all sides, and compare it with photos. Fix it until somebody who knows the place would recognise it.
5. Show the person the result next to a photo. Open a pull request only after they say yes.

## Look it up

- Get the outline from OpenStreetMap with the [Overpass API](https://overpass-api.de). It often has `building:part` outlines with a `height` too.
- Look at photos of every side, for example on Wikimedia Commons. Look at a satellite photo for the roof and the courtyards.
- Get the height from an official page. When sources disagree, measure: the width from the outline and a photo from straight in front give you the height.
- Do not write sizes from memory. Say in a comment at the top of `make.py` where they are from.

## Write make.py

`shapes.py` has simple shapes: boxes, outlines pulled up, turned profiles, domes, windows and beams. Work in metres, with x to the east, y to the north and z up. It is easiest to build the front facing south, and to turn everything at the end with `save(..., turn=degrees)`, counter-clockwise. `mughal.py` has pointed arches, onion domes, chhatris and battlements, for buildings like the ones in Delhi.

Good ones to start from:

- `models/coit-tower/make.py` is a simple tower
- `models/hawa-mahal/make.py` is a front with many bays, measured in a photo
- `models/jal-mahal/make.py` is a palace with four equal sides
- `models/eiffel-tower/make.py` is made of iron bars

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python models/<folder>/make.py
```

- Put the middle of the building at 0, 0 and the ground at 0. Go a few metres below 0 where the ground slopes.
- Start with the big shapes, and add what people recognise the place by. Leave out what you can't see from the street.
- Use a few plain colours from the photos.
- Stay below 50,000 triangles.

## Write model.json

It needs `name`, `lng`, `lat`, `license`, `author` and `source`. Use the title of the article in the English Wikipedia as the name, without anything in brackets or after a comma. The position is where 0, 0 of the model is, with 6 decimals. Use `CC0` for a new model, and the name the person wants as the author.

## Look at it

```bash
pnpm install
pnpm start
```

Open `http://localhost:8642/?model=<folder>&from=<degrees>`. `from` is the side you look from: 0 is north, 90 is east. Check that the model covers the building on the map, and that the front faces the right way.

## Rules

- Do not copy or trace models from other sites. Many have a license that does not allow it.
- Add one folder and change nothing else.
- Keep the pull request short: what the place is, where the sizes are from, and what is not right yet.
