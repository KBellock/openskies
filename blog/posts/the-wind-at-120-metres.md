---
title: The wind at 120 metres is not the wind you feel
description: Still air on the ground can be twenty-five percent windier where a drone actually flies. Open Skies scores flying conditions as ceilings, because no sunset makes rain safe for an unsealed aircraft.
date: 2026-12-25
tags: drone, aerial, wind, flight conditions
---

If there is a new drone under the tree this morning, here is the single most
useful thing to learn before the first flight: the wind you feel standing in the
garden is not the wind your aircraft is flying in.

Ground friction slows the lowest layer of the atmosphere. Climb out of it and the
wind picks up. A calm-feeling launch site can put a sub-250 gram drone into
something it struggles to fly home against.

<figure>
  <img src="/assets/blog/canyon-from-above.jpg"
       alt="Looking down into a deep, steep-walled canyon from the rim, with cloud above"
       width="1600" height="1067" loading="lazy">
  <figcaption>
    The aerial view is the easy part to want. The reason drone scoring exists is
    everything that decides whether you get it back.
  </figcaption>
</figure>

## Two questions, deliberately kept apart

Drone scoring answers two things that have nothing to do with each other.

**Is the scene worth flying for?** That is the landscape reading of light and
sky, taken from the air.

**Can a drone fly in this at all?** That is wind aloft, rain, cold, cloud base
and visibility — and each of those is a **ceiling** on the score rather than a
penalty subtracted from it.

The distinction matters. A penalty means a spectacular sunset can buy back a
dangerous hour. A ceiling means it cannot. No light makes rain safe for an
aircraft that is not sealed against it.

## The wind where it actually flies

The forecast carries a wind reading at 120 metres, which is roughly where a drone
works. When that reading is missing, the app scales the 10-metre wind up by 1.25.

That figure is measured rather than borrowed. The textbook power law suggests
1.43×, but Open-Meteo's own paired readings across seven US cities over a day ran
a median of about 1.12×, so the estimate sits between the two and leans on the
observation.

Sustained wind aloft sets the ceiling:

| Wind at 120 m | Highest possible score |
|---|---|
| 20 km/h (12 mph) | 100 |
| 25 km/h (16 mph) | 85 |
| 30 km/h (19 mph) | 60 |
| 35 km/h (22 mph) | 35 |
| 40 km/h (25 mph) | 12 |
| 45 km/h (28 mph) | 5 |

These are pitched at the smallest drones, because those are both the most common
and the least able to cope. DJI rates its Mini series to 10.7 m/s, about 38 km/h
— and that is the rating, not a target. A forecast cannot know which aircraft is
in your bag, so it assumes the small one.

## Gusts near the ground are a separate limit

Takeoff and landing happen in the bottom ten metres, so gusts there get their own
ceiling: 30 km/h still allows a perfect score, 40 caps you at 70, 50 at 40, and
60 at 15.

There is also a turbulence check. When gusts exceed the sustained wind by 20 km/h
or more, the air is rough enough that footage comes back jerky regardless of how
well you fly.

## Which direction to fly first

When the wind aloft is somewhere between noticeable and serious, the app tells
you which way it is coming from and adds one instruction: fly out into it, so the
way home is downwind.

Heading out downwind feels wonderful. It is also the classic way small drones are
lost, because it saves the hard, battery-hungry leg for the moment you have the
least power left.

## Rain, cold and the battery

Most consumer drones are not weatherproof. Falling rain or snow caps the score at
five. A thunderstorm caps it at zero with a single line: don't fly.

Cold is a battery problem rather than a safety one, so it is handled more gently.
Below freezing costs points and tells you to warm the packs first. Below −10 °C —
past what most drones are rated to — caps at thirty rather than grounding you,
because pilots do fly colder with warm batteries, and the app does not pretend
otherwise.

## Keeping it in sight

Every country's rules require visual line of sight, so anything that hides the
aircraft is a limit rather than a mood.

Fog caps at fifteen. Freezing fog caps at five, because ice builds on propellers
and the drone is out of sight within metres. Visibility under three statute miles
— the US commercial minimum — caps at fifty.

Cloud base gets the same treatment, estimated from how far the air is from
saturation. A base below 150 metres with substantial low cloud caps at thirty:
that is about where you fly, and cloud is an excellent way to lose an aircraft.

## The one rule it knows

Airspace rules are complicated, local and changeable, and the app does not
pretend to know them. It knows exactly one: the National Park Service bans drones
on its land.

Inside a park unit the score is capped at five and the breakdown says why, with
the unit named. Near a boundary, it warns you and gives the distance. Everything
else — controlled airspace, local ordinances, temporary restrictions — remains
yours to check before you fly, and the app says so on every drone forecast.

## The practical version

Check the wind aloft, not the wind on your face. Fly out into it. Warm your
batteries. And treat a ceiling as what it is — the app telling you that today's
light is not the deciding factor.
