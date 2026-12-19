# 2026 journey map

Heading image for the "2026 in Review" post. Breaks the house navy for the
holiday palette (pine green / Christmas red / cream / gold), same as
cover-37-happy-holidays.

- `cover-38-map-2026-journey.png` - static, 1200x630
- `cover-38-map-2026-journey.gif` - animated, 1000x525, route draws stop by stop

## Build

    python build_atlantic.py

Writes both files into `map-src/` next to the script; copy them into `covers/`.

## Data

Boundaries are public domain:

- `us-states.json`  - US state outlines (PublicaMundi/MappingAPI)
- `world-110m.json` - Natural Earth 110m admin-0 countries

## Projection

Mercator over the window lon -126..26, lat 22..58, so the US and western
Europe fit the same frame and both Atlantic crossings are visible.
Do NOT use the Albers USA conic here: it is defined for the US only and
distorts badly over Europe. Albers also grows y northward while the image
grows y downward, so a straight port of it renders the map upside down.

## Stops

Chronological, numbered on the map and in the footer strip. Atlanta's date
is still "Summer" pending the Summit NA Roadshow date.
