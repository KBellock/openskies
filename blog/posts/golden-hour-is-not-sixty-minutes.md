---
title: Golden hour is not sixty minutes
description: Golden hour is defined by the sun's angle, not the clock — which is why its length changes with your latitude and the time of year, and why Open Skies calculates it instead of guessing.
date: 2026-12-14
tags: golden hour, light, planning
---

Most photography advice treats golden hour as the hour after sunrise and the
hour before sunset. That is a useful rule of thumb and a poor description of
what actually happens in the sky.

Golden hour is a **sun angle**, not a duration. The warm, directional light
photographers are after appears when the sun sits in a narrow band close to the
horizon. How long the sun takes to cross that band depends entirely on how
steeply it is travelling — and that depends on where you are and what month it
is.

<figure>
  <img src="/assets/blog/longs-peak-raking-light.jpg"
       alt="Longs Peak lit warm by a low sun while the forested ridge below it sits in deep shadow"
       width="1600" height="1067" loading="lazy">
  <figcaption>
    The sun is only a few degrees up here. That is why it reaches the summit and
    nothing else — the ridge in front is already in shadow. Rocky Mountain
    National Park, Colorado.
  </figcaption>
</figure>

## Why the length changes

Near the equator the sun rises almost vertically. It crosses the golden-hour
band quickly, and the warm light can be gone in little more than twenty minutes.

Move toward the poles and the sun's path flattens out. In midsummer at high
latitude it can skim along just under the horizon for hours, and golden hour
stops being an hour in any meaningful sense.

Two practical consequences:

- **A fixed "one hour before sunset" alarm will be wrong most of the year.**
  It is too generous in the tropics and far too mean in a northern winter.
- **The same clock time gives you different light in June than in December**,
  even standing in the same spot.

## How Open Skies handles it

Open Skies does not work from sunset tables or fixed offsets. It calculates the
sun's true altitude for your exact coordinates at each hour, then reads the
light off that angle:

| Sun altitude | What it is |
| --- | --- |
| above 6° | ordinary daylight |
| −4° to 6° | **golden hour** — warm, low, directional |
| −6° to −4° | blue hour — even, cool twilight |
| −6° to −18° | night |
| below −18° | astronomical darkness |

Two details matter more than the table suggests.

**The band is not symmetrical.** Golden hour runs from 4° *below* the horizon to
6° *above* it. The light is already worth shooting before the sun clears the
horizon, and it stays good for a while afterwards — so a rule built around the
moment of sunset is centred on the wrong point.

**Light does not switch off at the edge.** A sun at 12° is visibly warmer and
more raking than a sun at 45°, but a strict band would score both as plain
daylight. Open Skies ramps the quality between the top of golden hour and
ordinary daylight instead, and the falloff is faster than linear, because light
degrades quickly once the sun starts to climb. By about 32° it reads as ordinary
daylight; past that the model starts counting the sun as actively harsh, which
is why a midday landscape scores poorly and a midday street scene does not.

<figure>
  <img src="/assets/blog/sunset-band-plains.jpg"
       alt="A narrow orange band along the horizon beneath heavy blue cloud, the sun already set"
       width="1600" height="1067" loading="lazy">
  <figcaption>
    A few degrees lower and the same evening becomes blue hour: the warm band
    collapses to the horizon and the light overhead goes cool and even.
  </figcaption>
</figure>

## What to plan around

The useful question is not *when is sunset* but *when is the sun between those
angles, here, today*. That is a calculation, not a rule — which is why the
answer changes if you drive an hour north, and why it is worth checking rather
than assuming.
