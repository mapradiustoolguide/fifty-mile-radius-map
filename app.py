import streamlit as st

st.set_page_config(page_title="50 Mile Radius Map: How to Check Any Area", page_icon="🗺️")

st.title("50 Mile Radius Map: How to Check Any Area")

st.markdown(
    """
A circle with a 50 mile radius is big. It reaches 50 miles (80.47 km) north, south, east and west of its centre,
and it covers roughly **7,854 square miles** (20,341 square km). That is why a **[50 mile radius map](https://mapradiustool.com/)**
is a favourite for regional sales territories, job searches and wide delivery areas.

## Why 50 miles?

Fifty miles is a natural limit for many decisions. It is about the longest sensible daily commute, the edge of a
typical regional sales patch, and a common cut-off for "local" in classified ads and recruitment listings.

## How to draw it

1. Enter an address, city or postcode as the centre, or click the map.
2. Type **50** in the radius box and choose miles.
3. Check the outline. Large circles can look stretched near the poles because web maps use a flat projection, but the distance on the ground stays correct.
4. Drop test points to see whether specific addresses are inside or outside.

## What 50 miles looks like in other units

| Unit | Value |
|---|---|
| Miles | 50 |
| Kilometres | 80.47 |
| Metres | 80,467 |
| Feet | 264,000 |
| Nautical miles | 43.45 |

## Straight line is not driving distance

A 50 mile radius is measured as the crow flies. Real driving distance to the edge can be 60 to 70 miles or
more once roads bend around hills, rivers and coastlines. For a commute or an on-call promise, check the real journey
time as well.

## Practical uses

- **Sales teams:** give each rep a home base and a 50 mile circle, then look for gaps and overlaps.
- **Job seekers:** see which employers fall inside your realistic commuting range.
- **Home buyers:** compare a shortlist of towns against one workplace.
- **Event hosts:** check which guests need accommodation rather than a day trip.

## A quick sanity check

Pick two or three towns near the edge and test them as points. If one is only 49.6 miles away, think about whether
you truly want to include it, because tiny changes in the centre can move it in or out.

Need the names of the towns inside the circle? Here is how to get a [list of towns inside a radius](https://mapradiustool.com/blog/find-cities-within-a-radius/) and export it.

If you want to compare smaller distances too, add a second and third circle at 10 and 25 miles to see how quickly
the covered area grows.
"""
)
