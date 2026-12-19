# Google Flow prompts, batch 02: Nash hero redo (loops that close)

## Why there's a batch 02

Batch 01's videos opened with headlight glare. The stills were long-exposure photos, so their light streaks were frozen into the frame. When Flow animated them, it turned each streak into a real car with headlights sweeping through the first 1–1.5 seconds. The camera also tracked down the street, so the last frame never matched the first, and the loop jumped.

The page uses trimmed loops from batch 01 for now:
- **Desktop:** take 1, from 2.0 seconds.
- **Phone:** take 2, from 1.6 seconds.

Both have a 1-second dissolve at the seam. On desktop that dissolve shows a faint double image of the buildings.

**Two changes fix both problems:**
1. **A normal-shutter still.** No light trails in the starting frame. The video adds the motion.
2. **The same still as the start and end frame.** The courier waits at a crosswalk with the camera on a tripod. Only the traffic behind and the rain move, so the clip can end exactly where it began.

**How to run them:**
- Run them in order, two takes of each.
- Drop the files in `flow\incoming\` or zip them to Downloads.

---

## 1. `nash-rx-hero-desktop-v2.png`, 16:9 image

```
Photograph, 16:9, normal shutter speed, everything crisp. A wide city
crosswalk at night just after rain, wet asphalt reflecting streetlights,
brick apartment buildings and a lit corner pharmacy window far across the
street on the left, softly out of focus. On the right third of the frame, a
delivery courier waits at the curb on an electric bike, one foot down,
facing left, dark navy helmet and dark technical jacket, face mostly hidden,
calm and still. On the bike's rear rack is a square insulated delivery box
in matte chartreuse (#C9FF00), plain on every side, with no lettering, no
logo and no stickers, the only saturated color in the image. The courier is
about one-third of the frame's height, so the street feels big around them.
Across the street, far behind the courier, a few cars are seen from the
side. No headlights point toward the camera. The left two-thirds of the
frame is calm and dark: wet road, crosswalk stripes, distant buildings.
Camera on a tripod at eye level, 35mm lens. Grade: cool, low-key, deep navy
shadows, no orange cast. No light trails, no long-exposure streaks, no lens
flare, no bloom, no headlight glare, no text, no signs with legible words,
no logos, no watermarks, no other chartreuse or yellow-green anywhere, no
warped wheels or hands.
```

## 2. `nash-rx-hero-mobile-v2.png`, 9:16 image

```
Photograph, 9:16 vertical, normal shutter speed, everything crisp. A narrow
city street at night after rain, seen from behind and slightly low, wet
asphalt reflecting streetlights, tall brick apartment buildings rising on
both sides into a dark sky. In the lower third of the frame, centered, a
delivery courier waits at a red light on an electric bike, one foot down,
seen from behind, dark navy helmet and dark technical jacket, still and
calm. On the bike's rear rack is a square insulated delivery box in matte
chartreuse (#C9FF00), plain on every side, with no lettering, no logo and no
stickers, the only saturated color in the image. Far down the street, cars
cross the intersection from the side. Their taillights and side lights are
small and soft, and no headlights point at the camera. The top half of the
frame is dark sky and building silhouettes, calm and uncluttered. Camera on
a tripod, 28mm lens. Grade: cool, low-key, deep navy shadows, no orange
cast. No light trails, no long-exposure streaks, no lens flare, no bloom, no
headlight glare, no text, no signs with legible words, no logos, no
watermarks, no other chartreuse or yellow-green anywhere, no warped wheels
or hands.
```

## 3. `nash-rx-hero-desktop-v2-loop.mp4`, 16:9 video, 8 seconds

In Flow, use **Frames to Video**:
- **Start frame:** your best take of image 1.
- **End frame:** the same image.

```
Locked-off tripod shot, 8 seconds. The courier waits at the curb on the
bike and stays still and sharp the whole time, with only a slight breath and
a small turn of the head. The chartreuse box does not move. Behind them,
across the street, cars glide past from side to side at an even pace, with
soft reflections moving across the wet road. Light rain falls through the
streetlight. The camera never moves. No headlights point at the camera, no
glare, no flare, no bloom, no light streaks, no cars or people passing in
front of the courier, no cuts, no zoom, no text, no logos, no change in
color grade. The last frame matches the first frame exactly.
```

## 4. `nash-rx-hero-mobile-v2-loop.mp4`, 9:16 video, 8 seconds

In Flow, use **Frames to Video**:
- **Start frame:** your best take of image 2.
- **End frame:** the same image.

```
Locked-off tripod shot, 8 seconds, vertical. The courier waits at the red
light on the bike, seen from behind, and stays still and sharp the whole
time, with only a slight breath. The chartreuse box does not move. Far down
the street, cars cross the intersection from side to side at an even pace,
with soft reflections moving on the wet road. Light rain falls through the
streetlights. The camera never moves and the top half stays dark and calm.
No headlights point at the camera, no glare, no flare, no bloom, no light
streaks, nothing passes in front of the courier, no cuts, no zoom, no text,
no logos, no change in color grade. The last frame matches the first frame
exactly.
```

If Flow won't take an end frame, run it with the start frame alone. I'll find the closest-matching frames and dissolve the seam as I did for batch 01. A locked camera makes that seam nearly invisible.

---

## What I check when they come back

- No light trails or glare in the stills.
- The chartreuse box is the only saturated color, and there's no lettering anywhere.
- In the videos, the camera doesn't move at all.
- Nothing crosses in front of the courier, and no headlights point at the camera.
- The first and last frames match. I measure the seam against a normal frame-to-frame change.
- The text side of the frame stays dark the whole time.
