---
name: nash-brand
description: Build or review any Nash website section, page, image prompt or motion piece so it follows the Nash brand system (Equilibrium in Motion, v1.0, 2026). Use before writing Nash page code, before writing a Google Flow or image prompt for Nash, and before calling Nash work finished. Includes tokens, the chartreuse rule, the Jolt spec, photography and illustration prompt templates, and a checker script.
---

# Nash brand: rules an agent can follow

Source: the public brand system at nash.ai/brand and Al Cook's post "Equilibrium in Motion: Introducing the New Nash Brand" (May 3, 2026). Where this file and the brand page disagree, the brand page wins. Quote it, don't paraphrase it, when you explain a decision.

Concept work sample by Ron Green. Not an official Nash document.

## 1. The idea everything comes from

Nash takes its name from the Nash equilibrium. Logistics never sits still, so equilibrium is something the system *holds while moving*. Every visual decision shows one of two states:

- **The world:** chaos, speed, friction, weather, scale. Shown honestly, never polished away.
- **The moment Nash acts:** chaos resolving into order. Shown rarely, sharply, in chartreuse.

If a design choice doesn't show one of these two states, ask why it's there.

## 2. Color

Tokens are in `tokens.css`. Use the tokens, never raw hex values in components.

| Token | Hex | Role |
|---|---|---|
| `--blue-50` | #F8FAFC | Light canvas, text on dark |
| `--blue-100` | #E5EDF6 | Light surface |
| `--blue-200` | #B1C4DC | Muted text on dark, borders on light |
| `--blue-300` | #5A7498 | Secondary text on light, hairlines on dark |
| `--blue-400` | #314868 | Raised surface on dark |
| `--blue-500` | #0B1F3A | Panel on dark |
| `--blue-600` | #01051E | Nash ink, the default dark canvas |
| `--chartreuse-50` | #C9FF00 | Signal flare. Pairs with dark blues only |
| `--chartreuse-200` | #193000 | Olive signal. Pairs with light blues only |

**The pairing rule:** bright on dark, dark on light. Chartreuse 50 only on Blue 400–600. Chartreuse 200 only on Blue 50–200.

**The Nash Flash (hard rule):** "Chartreuse never appears in body text, em, stats, tables, or link hovers. It signals the precise moment Nash has intervened."

Where chartreuse is allowed:

| Surface | Allowed |
|---|---|
| Website (public story) | Eyebrow labels; the one element that marks Nash acting (a confirmed route, a cleared exception, the Jolt halo); the signal box or drone in photos and illustrations |
| Nash Agent (operating product) | Primary actions, live status, thinking and typing indicators, beam borders. Chartreuse is primary here, not an eyebrow |

Where it is never allowed: body copy, emphasis, stat numbers, table cells, link hovers, decorative fills, chart lines that aren't the Nash outcome.

**Test before shipping:** count the chartreuse elements in a viewport. On the website, more than two (eyebrow plus one signal) means it has stopped meaning anything.

## 3. Type

All three are free on Google Fonts.

| Face | Use | Never |
|---|---|---|
| Host Grotesk (300–700) | Every heading, body, UI label, call to action | |
| Geist Mono | Tokens, timestamps, IDs, temperatures, route codes: anything an instrument would print | Headlines or body copy |
| Instrument Serif | A rare editorial moment where the page slows down and means it, at most one per page | UI or labels |

Scale (size/line height, tracking, weight):

| Role | Spec |
|---|---|
| Display | 52/56, −.03em, 500 |
| H1 | 40/44, −.025em, 500 |
| H2 | 28/32, −.02em, 500 |
| H3 | 20/26, −.01em, 500 |
| Body | 16/26, 0, 400 |
| Caption | 12/18, uppercase, +.14em, 500 |

Stat numbers are oversized Host Grotesk in white or Blue 50, never chartreuse.

## 4. Space and shape

- **Spacing:** 4px base unit with eight steps: 4, 8, 12, 16, 24, 32, 48, 64.
- **Radius:** 4 (chip, code), 12 (card), 16 (tile, pane), 999 (nav, status, pill).

## 5. Motion

Motion is "the visible trace of optimization at work." It is never decoration.

**Jolt, the one-shot aberration.** Use it only on the moment Nash intervenes: a confirmation, a resolution, a reroute.

| Property | Value |
|---|---|
| Total time | 550ms |
| Strike | Red/blue channel split, offset 3px, plus a chartreuse halo, at peak immediately |
| Resolution | Ease-out (easeOutQuint, `cubic-bezier(0.22, 1, 0.36, 1)`) back to sharp |
| Frequency | Once per event. Never looped, never on hover, never on page load |
| Haptics | Optional single tick on supported phones (`navigator.vibrate(10)`) |
| Reduced motion | Skip the split. Show the end state with the halo for 550ms, then remove it |

The mark's three canonical behaviors:

- **Fluid:** reshapes inside its hexagon.
- **Elastic:** stretches and snaps back.
- **Gravitational:** nearby trails bend toward it.

Use these on the mark only, not on cards or text.

**Aurora** is soft chromatic light bleed. It is the website's atmosphere for heroes and key art only, "the moment before the wormhole resolves." It moves slowly (the brand's aurora button sweeps on a 16s loop). Never put aurora behind body sections.

## 6. Photography

Rules from the brand page:

1. "The real world, captured in motion." Long exposure, light trails, motion blur, speed, friction, imperfection.
2. "Nash is the moment of focus inside them." One element is sharp: a courier, a signal box, a pallet.
3. "Human scale, huge systems." Put a person, bike or pallet inside large infrastructure for scale.
4. The chartreuse signal box (bag, tote, crate) carries the brand into the frame. It is the only chartreuse in the photo.
5. "Vibe stamp, not corner stamp." The logo sits bottom-right and is read last.
6. "Where possible, shot at customer locations."

**Honesty rule for generated images.** The brand's materiality line reads "In a world of AI slop, we are fascinatingly real." Any photo made with an AI generator is a concept stand-in. Label it that way in the build notes, and treat the prompt as a shot list for a real shoot at a customer location. Never present a generated image as a real Nash customer, courier or location.

### Photography prompt template

Fill every bracket. Never shorten the exclusions.

```
Photograph, [16:9 | 9:16 | 4:5]. [Scene: real place, time of day, weather].
Long exposure: [what streaks: traffic, crowds, rain, rail] blur into light trails
in deep navy, teal and cool white. In sharp focus inside the motion: [the one
subject: courier on e-bike, pharmacist at counter, pallet on dock], at human scale
within [the big system: city street, warehouse aisle, rail yard]. The only
saturated color in the frame is a matte chartreuse (#C9FF00) [insulated delivery
box | tote | crate] carried by the subject, plain with no lettering. Grade: cool,
low-key, rich shadows, no orange cast. 35mm lens, eye level, natural camera
grain. No text, no logos, no watermarks, no extra chartreuse anywhere else, no
lens flare stars, no plastic skin, no warped hands or wheels.
```

### Video prompt template (image to video)

Two rules learned the hard way on the first hero batch:

1. **Start from a normal-shutter still.** Never use a long-exposure still. Image-to-video turns frozen light trails into real headlights that sweep through the first second. Long exposure belongs in stills only. In video, the motion comes from the clip.
2. **For a loop, lock the camera.** Use the same still as both start and end frame. Let the world move (traffic, rain, crowds) while the Nash subject holds still and sharp. A tracking camera never returns to its first frame, so the loop jumps.

```
Start frame and end frame: the same normal-shutter still. Locked-off tripod
shot, 8 seconds. [Subject] holds still and stays sharp. [Background motion:
cars glide past behind, rain falls] at an even pace throughout. No headlights
toward the camera, no glare, no flare, no light streaks, nothing passes in
front of the subject. No camera move, no zoom, no cuts, no text, no logos.
The last frame matches the first frame exactly.
```

## 7. Illustration

The thesis: "show the world how it was, then show the Nash difference." A classical scene, vintage engraving or found art, interrupted by a single chartreuse Nash element (drone, scooter courier, sidewalk robot, parcel runner).

**Copyright rule:** use public-domain source art only. In the US that means works published before 1931, or works whose copyright has otherwise expired. Some examples on the brand page, such as Hopper's 1942 Nighthawks, are still under copyright, so don't use them for new work without a license.

### Illustration prompt template

```
Recreate the style and composition of [public-domain work, artist, year] as
[oil painting | copperplate engraving | etching]. Keep the period palette,
brushwork or line, and every figure in period dress. Insert one modern
element: a [delivery drone | courier on an electric scooter | sidewalk delivery
robot] in flat matte chartreuse (#C9FF00), lit to match the scene's light
source, placed on a third line and at the scale the scene's perspective
demands. It is the only chartreuse and the only modern object. No text, no
logos, no frame, no signature.
```

## 8. Materiality and 3D

Perspex, glass, metal, light, fabric. Treat tangible objects as brand assets.

- **Clear perspex:** IOR 1.49, transmission 1, roughness 0.02–0.08, edges catching a cool rim light.
- **Frosted perspex:** same, roughness 0.35–0.5.
- **Light:** one key from upper left, a cool blue rim, Nash ink (#01051E) world. A real contact shadow.
- **Chartreuse on objects:** a single emissive signal element, lit only in the "Nash acted" state.
- **Ship it** as a transparent-background still or scrubbed sequence before reaching for real-time 3D.

## 9. Voice

We are "your most ludicrously well-informed friend about logistics and commerce."

| Do | Don't |
|---|---|
| Write like one specific person talking to one specific person | Shout into the void |
| Use the simplest words that stay accurate | Brag about "AI." Show the outcome instead |
| Explain why something matters, not just what it is | Use jargon unless it is exact and useful |
| Be serious when the situation calls for it | Use frat, jock or exclusionary humor. Ever |
| Say the world is hard, and that Nash is built for it | Polish away every imperfection into meaninglessness |

Healthcare copy is serious by default. A missed cold-chain window is a patient's medicine.

## 10. Two surfaces

| Website | Nash Agent |
|---|---|
| Atmospheric, motion-led, restrained signal | Solid, instrumented, chartreuse as primary |
| Aurora in heroes | Beam-border cards, scan lines, status pulses |
| Frosty nav, eyebrow chartreuse, hero kinetics | ALERT → WATCH → OK badges; chartreuse means "Nash intervened" |

When a website section embeds a product view, it follows the Agent rules inside the panel and the website rules outside it.

## 11. Before calling Nash work finished

```
node brand-skill/nash-brand/brand-check.mjs <file-or-folder>
```

The checker fails on:
- Chartreuse in text-level elements or stat classes.
- Chartreuse in `:hover` rules.
- Raw hex values that aren't Nash tokens.
- Font families other than the three.
- A Jolt longer than 600ms or set to loop.

Then look at the rendered page yourself:
- Desktop and phone screenshots.
- The chartreuse count per viewport.
- The Jolt with reduced motion on and off.
- Contrast of every text pair against the brand's WCAG table.
- Keyboard focus on every control.
