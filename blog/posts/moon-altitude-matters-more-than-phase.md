---
title: For the Milky Way, where the moon is matters more than its phase
description: A full moon low on the horizon costs you less than a half moon overhead. Open Skies scores moonlight as brightness multiplied by altitude, not phase alone.
date: 2026-12-15
tags: astrophotography, moon, milky way
---

Ask most planning apps about a night's astrophotography and they will tell you
the moon phase. It is the wrong number on its own.

A moon only washes out the sky if it is **in** the sky. A full moon sitting two
degrees above the horizon is dim, reddened by the atmosphere, and lighting the
landscape rather than the stars. The same moon overhead floods everything. Phase
alone cannot tell those two nights apart, and they are not remotely the same
night to shoot.

<figure>
  <img src="/assets/blog/moon-low-horizon.jpg"
       alt="A full moon low in the sky, deep orange from the thickness of atmosphere it is shining through"
       width="1055" height="806" loading="lazy">
  <figcaption>
    A full moon, but barely above the horizon — reddened and dimmed by the
    atmosphere it is shining through. The stars behind the camera were still
    perfectly workable.
  </figcaption>
</figure>

## How Open Skies scores it

The app combines the two numbers into one:

```
washout = illumination × sin(altitude)
```

Illumination runs 0 at new moon to 1 at full. The sine term is 0 when the moon
sits on the horizon and 1 when it is directly overhead. Multiply them and you
get how much the moon is actually costing you tonight.

That produces some useful results:

- **Moon below the horizon** — washout is zero, and the score gets a flat bonus.
  Nothing the moon does matters when it is not up.
- **Full moon at 10°** — illumination 1.0, sine about 0.17. Washout 0.17, which
  the app describes as little sky glow with the stars still visible.
- **Half moon at 60°** — illumination 0.5, sine about 0.87. Washout 0.43, worse
  than the full moon in the previous line despite half the phase.

A naive phase-based rule would rank those two backwards.

## The window people miss

There is a narrow condition that is better than a dark sky for a certain kind
of picture: a moderate-phase moon, low down. It is too weak to drown the stars,
but it is still throwing warm light across the landscape from the side.

That is a lit foreground and a full Milky Way in the same frame, without
blending two exposures. It happens around moonrise and moonset, it does not last
long, and you will miss it entirely if you are only reading the phase.

## What to check instead

Open Skies works out the moon's altitude for your coordinates at each hour, so
the breakdown tells you the phase **and** where the moon will be sitting. The
question worth asking is not "is it a new moon" but "is the moon down, or low,
while the core is up".
