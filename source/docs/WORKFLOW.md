# How I made it: Nash healthcare concept

Ron Green · work sample for the AI Brand Design Lead role · concept only, not affiliated with Nash

## What I picked and why

I started from nash.ai/healthcare. Its copy is sharp and serious, which is right for medicine. But the page tells the story with a still photo of pill bottles in a box and a static timeline. The brand page, meanwhile, has three ideas built for exactly this story, and the page doesn't use them yet:

- **Photography in motion, with one sharp Nash element.**
- **Materiality:** perspex, glass, metal, light.
- **The Jolt:** "a 550ms decay that signals the system just moved," reserved for the moment Nash intervenes.

A cold-chain delivery has that moment built in: a courier's cooler starts warming, and Nash reroutes before the medicine is lost. So I kept the copy and rebuilt the hero and custody chain around it.

## The workflow

**1. The brand as a system an agent follows** (`brand-skill/nash-brand/`)
- I turned nash.ai/brand into a skill file Claude Code reads before it writes a line of Nash code. It has tokens, the chartreuse rule, the Jolt spec, the photography and illustration rules, and voice.
- It includes fill-in prompt templates for photography, video and illustration, so any marketer gets on-brand output from the same rules.
- `brand-check.mjs` enforces the hard rules in code. It fails a build that puts chartreuse in body text, stats, tables or hovers, uses a color or font outside the system, or lets the Jolt loop or run long. This page passes it.
- Two rules I added from the brand's own principles:
  - Public-domain art only for the illustration series.
  - Generated photos are labeled as concept stand-ins, because Nash is "fascinatingly real."

**2. Photography from the brand rules** (`flow/FLOW_PROMPTS_01.md`, `FLOW_PROMPTS_02.md`, `TAKES.md`)
- The hero prompt comes straight from the photography template: a wet street at night, one courier sharp, and a chartreuse insulated Rx box as the only saturated color.
- It has separate desktop and phone compositions, so the copy always sits on calm space.
- The first batch used a long-exposure still. Image-to-video turned its frozen light streaks into headlights sweeping across the headline, and the tracking camera never returned to its first frame, so the loop jumped. I checked every take frame by frame, measured the seams, and rewrote the prompts: a normal-shutter still, a locked camera, the courier waiting at a crosswalk while traffic moves behind, and the same frame to start and end. The second batch loops cleanly. Both rules are now in the brand skill.
- Each prompt is also a shot list for a real shoot at a customer pharmacy.

**3. Materiality in Blender** (`blender/build_rx_case.py`)
- The case is scripted, not hand-modeled, so it can be rebuilt or changed in minutes: clear and frosted perspex, aluminum handle and latches, amber vials, frosted cold packs, an LED temperature bar.
- It renders twice, as a 72-frame turntable in the everyday state and in the "Nash acted" state, where the LEDs and lid line light chartreuse.
- The page scrubs the turntable with scroll and crossfades to the acted state only while Nash is acting.
- The first render looked ashy: everything inside the case was a washed-out gray. I traced it one variable at a time, removing the shell, the denoiser, the roughness and the film setting. The cause was the invisible shadow-catcher floor. The camera never sees it, but the acrylic reflected it as a lit white sheet over the contents. The fixes:
  - An ink floor material, so the acrylic reflects a dark tabletop.
  - Shadow rays allowed through the acrylic, so the key light reaches the contents.
  - White key light instead of blue.
  - Gel packs in Nash blue-300.
  - A real carton band and navy flip-off caps.

**4. The page** (`site/`)
- **Hero:** footage, Nash's own headline and the brand's Aurora button as the call to action, plus a Geist Mono instrument strip.
- **Custody chain:** six steps from dispense to doorstep. At 11:40 the cooler drifts (a WATCH badge, no chartreuse). At 11:41 Nash reassigns, and that is the only moment the page fires the Jolt and shows chartreuse outside the footage. Even the eyebrows stay blue so the flare means something.
- **Built for real use:**
  - It works on phones, with the case and readout pinned above the steps.
  - Reduced motion gets end states and a halo instead of the split.
  - The case images load after the first frame.
  - Animation stops when the section is offscreen.

## Tools

Claude Code for the page, the skill and the checker. Google Flow for stills and video. Blender 5.2 (Cycles) for the case. Playwright screenshots and recordings on desktop and phone for review. ffmpeg for loop seams and frame checks.

## What I'd do next with the team

- Run the skill across the other industry pages and turn the brand checker into a CI check.
- Commission the real shoot from the prompt, and build the public-domain illustration series for the eight industry cards.
