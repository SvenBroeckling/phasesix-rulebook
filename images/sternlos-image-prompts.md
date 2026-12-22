# Image prompts: Sternlos

The world book `sternlos` (Europe in 2070, formerly "Projekt 2070") needs a title image, a page background and one full-page image per chapter. This file records how they were made, so any of them can be rendered again in the same look. The title and the 22 chapter images were rendered with FLUX; the page background was derived from the character sheet background (see "Page background" below). The world's image style is the one on PhaseSix (`/worlds/sternlos/image-prompt.md`). The notes below only add what the rulebook needs on top of it.

## Model and settings

- FLUX.3 klein (distilled, int8) through ComfyUI on gerion, `http://gerion:8188`, workflow `flux3_klein_t2i` (local copy `~/Nextcloud/RPG/PhaseSix/werkzeuge/flux3_workflow.json`).
- 16 steps, cfg 1, sampler `euler`, scheduler `simple`, denoise 1, empty negative prompt.
- Tooling: `werkzeuge/render.py <jobs.json> <ids.json>` queues jobs and builds the prompt from head, subject and tail. `werkzeuge/render_frei.py` takes a complete prompt without head and tail. `werkzeuge/fetch.py <ids.json> <dir>` waits for the queue, downloads the PNGs and makes contact sheets. They live in `~/Nextcloud/RPG/PhaseSix/werkzeuge/` and load the workflow and the head and tail from their own folder, so they run from any directory; `render.py` takes another head and tail file as an optional third argument. A job is `{"name": [width, height, [seeds], "subject"]}`.
- Seeds: every image is rendered with at least two seeds per attempt (the title with three), and the best one is kept. Chapter images started at seed 7100 (two per key, in the order of the list below), the title at 7070. Re-renders use new seeds from 7300 upward, those of December 2026 from 7600 upward. The seed used is noted with each subject. It leads back to the same motif, but not to the exact file, because the images were upscaled afterwards.
- Render time on gerion: 94 renders in about 28 minutes of GPU time, 17.5 seconds per image on average (1056x1424; the 1312x1760 title takes a little longer).

## How a prompt is assembled

A prompt is the fixed head, one subject line and the fixed tail, joined with spaces (`~/Nextcloud/RPG/PhaseSix/werkzeuge/kopf_schwanz_sternlos.json`, keys `HEAD` and `TAIL`). Head and tail are used verbatim:

Head:

```
Photorealistic digital concept art for a near-future roleplaying game set in Europe in 2070, a highly detailed cinematic render with a slight painterly finish. People have real-looking faces, natural skin with pores and believable proportions. The image fills the whole frame edge to edge, without borders or black bars.
```

Tail:

```
Moody volumetric light with visible light sources that glow softly, wet surfaces that mirror the lights, teal and magenta neon against warm sodium-orange street light, a light haze in the air, rich saturated colours, soft bloom, fine detail on every material, shallow depth of field, a gritty, lived-in atmosphere. Bright, open exposure: the main subject is well lit, the shadows stay light enough to show detail, and nothing sinks into black. Signs, screens and billboards show only pictures, pictograms and abstract light. No text, no lettering, no logos, no watermark, no signature, no frame.
```

## Sizes

The build stretches each image to the full page, so the aspect ratio has to match (`utils/chapterpage.tex`, `utils/titlepage.tex`, `document-body.tex`).

| Image | Render size | Final size |
|---|---|---|
| Chapter images `images/chapters/sternlos-{key}.jpg` | 1056x1424 | 2592x3488, JPEG with quality 92 |
| Title `images/sternlos-title.jpg` | 1312x1760 | 2592x3488, JPEG with quality 92 |
| Background `images/sternlos-background.jpg` | not rendered, derived from the 1400x2100 sheet background | 1496x2208, enlarged to 2244x3312, JPEG with 108 dpi |

2592x3488 is about 300 dpi on A4 and the largest size at which FLUX.3 klein rendered cleanly in a reasonable time (135 seconds per image). All chapter images and titles are stored in this size.

Look for a good image at 1056x1424 first, which takes 12 seconds per render. Then upscale it:

1. Scale the chosen render to 2592x3488 with a Lanczos filter.
2. Run it through FLUX as img2img with the same prompt and seed and a denoise of 0.2 to 0.3. This adds fine detail and keeps the picture. A denoise of 0.55 already changes it.
3. Compare the result with the original, above all faces, hands and patterns.
4. Write the JPEG:

```shell
magick upscaled.png -strip -alpha off -sampling-factor 4:4:4 -quality 92 images/chapters/sternlos-combat.jpg
```

## Jacket image

`images/sternlos-cover.jpg` continues the title image to the left for the hardcover jacket (see "Print files" in `AGENTS.md`). The title was placed on a canvas of 1936x1328 at the position of the front cover, everything around it was masked and rendered with the title as reference image (16 steps, seed 8101). The left part was then upscaled to 2624x3360 as described above, and the title was put back at full resolution. The jackets of the other books were made the same way: phasesix with seed 8101, nexus with 8102, tirakan with 8101.

## Layout on the page

- Chapter pages put a 40 % black layer over the image, the chapter number in white at the top left and the chapter title in large white letters at the bottom right. The subject therefore sits in the middle of the picture, and the corners can be busy as long as they are not glaring white.
- The title page puts the same 40 % layer over the image and the book title and subtitle in white in the upper third. The title prompt keeps the upper third as calm night sky.
- The background lies behind every text page. Black body text and the white page number (top outer corner) sit on it. Like the other books, it is a light, calm panel in a dark frame. The type area (3 cm side margins, 3.5 cm top and bottom on A4) lies entirely on the frosted glass.

## No text

FLUX writes made-up lettering onto every sign, screen, package and form. The rules:

- The tail forbids text, lettering, logos, watermarks, signatures and frames, and says that signs and screens show only pictures, pictograms and abstract light.
- A billboard in a subject is "a pure painting without lettering". Packages, tickets, cards and pouches are "plain, without lettering".
- Augmented-reality overlays are described as abstract shapes only ("plain circles and bars of cyan light"), never as menus, labels or numbers.
- Screens that are not needed for the scene are left out of the subject, because every screen is a chance for garbled text.

Check: every final image was looked at in full size. An image is rejected when it shows readable or garbled letters, digits or logo-like marks anywhere (including small out-of-focus screens in the background), broken hands or faces, extra limbs, or when it leaves the style (no rain or neon, wrong era, East Asian signage). A rejected image is rendered again with a new seed, if needed with a changed subject, up to three attempts.

## Reused assets

The existing pictures of the world were checked first:

- `~/Nextcloud/RPG/PhaseSix/Sternlos/Bilder/projekt2070_logo.png` (500x500, no lettering): too small and too flat for a full page. It can serve as a small emblem later, it is not used here.
- `~/Nextcloud/RPG/PhaseSix/Sternlos/Bilder/epoche_runner_v2.png` (1536x864): landscape. A portrait crop at 0.743 keeps less than half the width and cuts the group of runners apart. Its look (runners in an old town street, the recruitment billboard) is carried over into the introduction and title subjects instead.
- `~/Nextcloud/RPG/PhaseSix/Sternlos/Bilder/*/final/` (foes, items, riot gear) and `~/Nextcloud/RPG/PhaseSix/Grundspiel/Bilder/fahrzeuge/final/` and `waffen/final/` (vehicles, weapons): almost all are landscape (1152x864, 1152x768) or square, so a portrait crop would lose the subject and need strong upscaling. The few portrait foes (864x1152: Werber, Prüfer, Nullpunkt-Führerin, Hausgeist im Schutzmodus) are NPC portraits and do not work as chapter openers. Their motifs (wireframe ICE, order service, awakened rats, the Funklochgeist) went into the foes subjects.

The title and all 22 chapter images were therefore rendered fresh in portrait format.

## Page background

`images/sternlos-background.jpg` is not a FLUX render of its own. It is derived from the character sheet background `images/sternlos-sheet-background.jpg` (made at 1400x2100, from the session projekt-2070-02; original `~/Nextcloud/RPG/PhaseSix/Sternlos/Bilder/marke/final/`): dark metal frame, teal and magenta neon, five gold stars at the top, frosted glass in the middle. The sheet version has a cathedral and tower silhouettes in the bottom corners. Body text runs over those corners in the book, so they are removed:

1. The inner frame is close to mirror-symmetric top to bottom: the teal edge lies at rows 133 to 168 at the top and 1961 to 2000 at the bottom, so row `y` mirrors to row `2133 - y`.
2. Rows 1420 to 2026 of the inner area (columns 82 to 1321, so the outer frame with its magenta neons stays as it is) are replaced by the mirrored top rows. Rows 1250 to 1420 blend smoothly from the original into the mirror; the left and right mask edges are feathered over 12 px. That brings back the teal lines and inner corners the silhouettes had covered, with the same frosted texture.
3. The result is scaled to exactly 1496x2208 with Lanczos (`-resize '1496x2208!'`, a horizontal stretch of 1.6 %, so the frame stays complete), 8-bit RGB PNG without alpha.

The script, run with `uv run --no-project --with numpy --with pillow python patch.py sheet.png patched.png`:

```python
import sys
from PIL import Image
import numpy as np
im=np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(np.float32)
AX=2133                    # mirror axis: top teal edge rows 133..168 <-> bottom 1961..2000
Y0,Y1,YE=1250,1420,2026    # blend start, full replacement from, last replaced row
X0,X1=82,1322              # outer frame with the magenta neons stays untouched
out=im.copy(); ys=np.arange(Y0,YE+1)
src=im[AX-ys][:, X0:X1]
a=np.clip((ys-Y0)/(Y1-Y0),0,1)[:,None,None]; a=a*a*(3-2*a)
xa=np.ones(X1-X0); f=12; xa[:f]=np.linspace(0,1,f); xa[-f:]=np.linspace(1,0,f)
m=a*xa[None,:,None]
out[Y0:YE+1, X0:X1]=im[Y0:YE+1, X0:X1]*(1-m)+src*m
Image.fromarray(out.clip(0,255).astype(np.uint8)).save(sys.argv[2])
```

The type area has a mean grey of 204 of 255 with a standard deviation of 3.7, calm enough for black text. It is somewhat darker than the NEXUS background (226) because it matches the sheet.

## Images

Each entry gives the target file, the render size, the seeds tried (in the order of the attempts) and the seed used, then the subject line of the used render. The subject goes between head and tail. Where an earlier attempt had a different subject, only the final subject is listed; earlier attempts failed on garbled text in signs, posters, number plates and labels, and the final subjects avoid those things.

### `images/sternlos-title.jpg`

Render 1312x1760, final 1760x2368. Seeds tried: 7070, 7071, 7340, 7341, 7342, 7380, 7381, 7382. Used: 7381.

```
A rain-soaked lane of crooked half-timbered houses in a German old town at night, seen from street level. It is a quiet residential lane without shops: the old houses have warm lit windows, wooden shutters, cables and satellite dishes on their walls, and teal and magenta light falls on their beams from glowing round lamps. At the end of the lane a gothic cathedral spire rises between two smooth glass corporate towers, and high above them a giant round lens hangs in the sky and glows softly like a calm, watching eye with a ring of cyan light. The sky is a deep starless blue-black with low clouds lit faintly from below by the city. In the lower third three runners walk away from the viewer across the wet cobblestones toward the cathedral: a woman with a chrome cybernetic arm, a lanky man in a long coat, and a street mage in a dark hooded jacket with faint amber sigils of light trailing from her fingers. Small floating holographic five-star icons hang above two passers-by. The upper third of the picture is calm open sky around the watching lens.
```

Two small signs with garbled lettering (a green panel on the right house, a vertical sign in the middle distance) were blurred out with `magick -region 66x205+1168+1172 -blur 0x9 +region -region 50x155+698+1042 -blur 0x9 +region` on the raw render. The blurred patches are visible as soft light blocks if you look for them.

### `images/chapters/sternlos-introduction.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7100, 7101. Used: 7101.

```
A narrow street of crooked half-timbered houses in an old German town at dusk in the rain, seen from street level. Above the street runs a maglev track on grey concrete pillars, and beneath it a street market with food stalls under plastic awnings. Two runners walk toward the viewer through the crowd: a woman of about thirty with a chrome cybernetic arm, its pistons and cable bundles visible, and a lanky older man in a long coat with a thin data cable plugged into a port at his temple. Above the rooftops hangs a huge advertising screen showing a beaming family hugging a glowing refrigerator in golden heavenly light, a pure painting without lettering. Behind the old houses rise smooth glass corporate towers and a gothic church spire. Small floating holographic five-star icons hang above a few passers-by. Delivery drones the size of suitcases cross the deep blue evening sky.
```

### `images/chapters/sternlos-character.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7102, 7103, 7320, 7321. Used: 7321.

```
Three very different people stand side by side on a wet railway platform under a concrete canopy at night, seen from the knees up, each looking in a different direction. On the left an elderly man with grey mottled skin like weathered stone and pale eyes, otherwise human, in a long wool coat. In the middle a young woman who is a humanoid android with smooth matte synthetic skin, short black hair and a faintly glowing seam along her jaw and temple, wearing a plain yellow rain jacket. On the right a stocky bearded man of about forty with a smooth chrome cybernetic arm, its pistons and cable bundles visible, in a worn work jacket. Behind them, out of focus, a maglev train glides into the dark station, lit only by plain round lamps, and high above the tracks a giant screen shows a smiling woman offering a bowl of pudding, a pure painting without lettering.
```

### `images/chapters/sternlos-create.jpg`

Render 1056x1424, upscaled to 2592x3488 with denoise 0.3. Seeds tried: 7660 to 7671. Used: 7669.

```
A young woman of about twenty-five with dark shoulder-length hair in jeans and boots stands in her cramped flat at night on the left of the picture, seen in full figure from behind and slightly from the side, and tries on a grey armoured hoodie, a soft fabric hoodie with a hood and matt steel plates on both shoulders. She closes the zip at her chest with both hands. Both boots stand flat on the bare wooden floor, with a clear gap of floor between her and the bed. She faces a tall mirror leaning against the wall in front of her and looks into it. The mirror shows her from the front in the same pose, both hands at the zip, the same grey hoodie with the same steel plates on both shoulders, the same jeans, both boots on the floor, her face serious, her eyes on herself, and behind her the dim room with a door and a warm lamp. On the unmade bed on the right in the foreground lie her choices: a compact pistol, a small hacking deck with coiled cables, a cybernetic eye in an open padded case, a pair of glasses with cyan lenses and a folded street map without lettering. Around her reflection in the mirror float a few abstract glowing shapes of an augmented reality overlay, plain circles and bars of cyan light. Through a rain-streaked window on the right beside the mirror the plain magenta and teal glow of an old European street, without any signs, and the windows of a nineteenth-century apartment block opposite.
```

### `images/chapters/sternlos-rolls.jpg`

Render 1056x1424, upscaled to 2592x3488. Seeds tried: 7600 to 7627. Used: 7612.

FLUX never got every die right, even with each face described: in every render at least one die showed the same number twice or a face without a valid pattern. The image was made in four steps:

1. Render three dice at rest and describe each visible face:

```
Close-up of a scratched wet steel table in a cellar bar. Three large black six-sided dice with glowing cyan pips have just come to rest on it, clearly apart from each other, sharp and in full focus, seen from slightly above. Left die: one pip on the top face, two pips on the left side face, three pips on the right side face. Middle die: six pips on the top face, five pips on the left side face, three pips on the right side face. Right die: two pips on the top face, three pips on the left side face, one pip on the right side face. No die shows the same number twice. A man's hand is still open above them after the throw, no face is in the picture. Beside the dice stand a half-empty glass of beer and, apart from it, a white candle in a small plain glass. Behind, out of focus, the vaulted red brick ceiling of an old European cellar with warm hanging lamps, bare brick walls and two card players at another table.
```

2. Count every visible face. Cover wrong pips with the dark surface next to them and copy correct pips from a face with the same perspective. No number may appear twice on a die, and two faces that touch must not add up to 7. The result reads (top, left, right): 1, 3, 5 on the left die, 5, 4, 6 on the middle die and 4, 5, 1 on the right die.
3. Remove the guests in the background with an edit, seed 7691. The corrected image is the reference (`ReferenceLatent`):

```
Remove both men in the background. The table behind is empty, with two empty wooden chairs and the candle. No people in the background. Keep the hand, the three dice with exactly the same dots, the beer glass, the candle in front, the light and the framing unchanged.
```

4. Upscale with denoise 0.25 and seed 7612. The prompt names the corrected numbers, so that it does not contradict the picture:

```
Close-up of a scratched wet steel table in a cellar bar. Three large black six-sided dice with glowing cyan pips have just come to rest on it, clearly apart from each other, sharp and in full focus, seen from slightly above. Left die: one pip on the top face, three pips on the left side face, five pips on the right side face. Middle die: five pips on the top face, four pips on the left side face, six pips on the right side face. Right die: four pips on the top face, five pips on the left side face, one pip on the right side face. No die shows the same number twice. A man's hand is still open above them after the throw, no face is in the picture. Beside the dice stand a half-empty glass of beer and, apart from it, a white candle in a small plain glass. Behind, out of focus, the vaulted red brick ceiling of an old European cellar with warm hanging lamps, bare brick walls and an empty table with two chairs and a candle.
```

Count the pips again after the last step.

### `images/chapters/sternlos-combat.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7108, 7109, 7300, 7301, 7360, 7361. Used: 7360.

```
A firefight in a narrow old town street of half-timbered houses at night in the rain. In the foreground a young woman crouches behind a parked grey delivery van, seen from the side; her right arm is a chrome cybernetic arm with visible pistons and cable bundles, and in that chrome hand she fires a compact matte black pistol, a bright muzzle flash at its barrel. Further down the street two corporate guards in smooth dark armour and helmets with tinted visors advance with compact rifles, one of them kneeling behind a bollard. Sparks fly from the van's door where bullets hit. The old houses have dark windows and closed wooden shutters, without any shop signs, and old iron street lamps glow sodium-orange; teal and magenta light falls from a side street. Above the street hovers a plain matte grey police drone the size of a suitcase with four rotors and a white searchlight that sweeps over the wet cobblestones.
```

Garbled lettering on the drone's side was blurred out with `magick -region 44x26+722+193 -blur 0x8 +region` on the raw render.

### `images/chapters/sternlos-foes.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7110, 7111, 7302, 7303. Used: 7303.

```
Seen from low down in a wet concrete underpass at night: three officers of a municipal order service in bulky dark grey armour with round riot shields and stun batons step out of the haze toward the viewer, their helmet lamps glowing white. Above them hovers a black combat drone with four rotors, a small gun turret under its belly and a red sensor light that glows softly like a calm, watching lens. Broken glass and a burning rubbish bin lie on the ground. The walls on both sides are clean white tiles, plain and bare, with a row of caged lamps. At the far end of the underpass the haze glows orange from the street lamps outside.
```

### `images/chapters/sternlos-equipment.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7112, 7113. Used: 7113.

```
Gear laid out on a stainless steel workshop table seen from above at a slight angle: a compact pistol, two spare magazines, a short stun baton, a small hacking deck with coiled cables, a pair of glasses with cyan lenses, a first aid pouch, a folded armoured jacket, a small quadcopter drone the size of a book and a plain cup of pudding without lettering. A gloved hand places a knife beside them, no face is in the picture. Behind, out of focus, a cluttered garage workshop in an old brick building with tools on the wall and a neon pictogram of a wrench.
```

### `images/chapters/sternlos-wounds.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7114, 7115, 7304, 7305. Used: 7305.

```
A backroom clinic in a vaulted cellar at night. A runner lies on a steel table, a young man with a pale sweating face and his eyes half closed, his torn jacket open and a bleeding wound on his shoulder. A street doctor of about sixty with grey stubble and a large cybernetic eye with a ring of cyan light in the iris bends over him and stitches the wound. He wears a plain grey coat without badges and blue gloves. On a tray beside them lie rolled bandages and a pen-shaped injector. A plain monitor shows only a glowing green heartbeat line. Bare bulbs and a teal neon tube light the bare old brick walls, with no pictures or posters on them.
```

### `images/chapters/sternlos-advancement.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7116, 7117, 7306, 7307. Used: 7306.

```
At dawn after rain on the flat roof of an old nineteenth-century apartment block, a young woman with a chrome cybernetic arm, its pistons and cable bundles visible, practises a fighting stance against a small hovering training drone with a soft blue light. An older man with grey hair and a scarred face sits on a crate nearby with a thermos and watches her with a calm expression. Puddles on the roof mirror the pale pink and blue morning sky. Behind them the skyline of a German city lies in soft morning mist: old church towers, cranes and smooth glass towers with plain dark facades and only a few lit windows, and a maglev track curving between the buildings.
```

### `images/chapters/sternlos-magic.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7118, 7119. Used: 7119.

```
A street mage, a young woman with short dyed hair in a dark hooded jacket, stands in a ring of glowing amber runes on the wet floor of a disused railway underpass at night. Faint amber sigils of light trail from her raised fingers, and in the haze in front of her a translucent shape of pale light takes the form of a large stag. Her friend, a broad man in a rain jacket, watches from behind her with a torch in his hand. A faint line of golden light runs along the ground through the underpass like a glowing vein. Rusty pipes, old brickwork and dripping water surround them.
```

### `images/chapters/sternlos-bodymodifications.jpg`

Render 1056x1424, upscaled to 2592x3488 with denoise 0.2. Seeds tried: 7120, 7121. Used: 7121.

```
A clean but cramped back-street clinic at night. A man of about thirty-five sits shirtless in a reclined surgical chair while a cyber surgeon in a green scrub cap and magnifying goggles attaches a chrome cybernetic arm with visible pistons and cable bundles to his shoulder, a small robotic arm with a fine tool helps her. On shelves behind them stand glass jars with spare cybernetic eyes and coiled cables. Through a window the rain and neon of an old European street.
```

The first version had a sentence about a glowing outline of an arm floating in the air, and FLUX drew that arm with two hands. The outline was removed with an edit of the finished image, seed 7680:

```
Remove the floating cyan hologram arm in front of the window. Behind it the wall, the window frame, the rain-streaked glass and the blurred neon street continue. Everything else stays exactly the same.
```

Only the area of the outline was taken from the edit, the rest is the original image. After the upscale, the colours were matched to the original (difference of both images blurred with a radius of 24 pixels), because the skin had turned redder.

### `images/chapters/sternlos-vehicles.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7122, 7123, 7322, 7323. Used: 7323.

```
A chase at night on a wet elevated road that winds between old church towers and glass corporate towers. In front a battered dark compact car without badges races toward the viewer with its headlights blazing and spray rising from its tyres, its number plate plain and blank. Right behind it a plain white police car without markings, with a blue light bar on its roof, and a motorcycle whose rider wears a black helmet. Above them a plain grey police drone with four rotors and a white searchlight follows the car. Below the road a maglev train glides along its track, and the lights of the city stretch into the haze.
```

### `images/chapters/sternlos-license.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7124, 7125, 7324, 7325, 7370, 7371. Used: 7371.

```
A long windowless waiting room in a public office at night, with rows of orange plastic chairs bolted to the floor. The walls are bare pale grey concrete without posters, screens or signs, and cold white ceiling panels light the room. A few tired people wait: an old woman with a shopping bag, a young father holding a sleeping child, a man in a rain-soaked coat holding a small blank paper ticket. Behind a long glass counter floats a translucent hologram of a smiling clerk made entirely of soft cyan light, the wall visible through her body, looking to the side with a calm expression. A small cleaning robot rolls over the wet grey linoleum floor, and a potted plastic plant stands in the corner. A teal neon tube along the ceiling and a magenta glow from a corridor at the far end tint the grey room.
```

### `images/chapters/sternlos-appendix-templates.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7126, 7127, 7308, 7309. Used: 7308.

```
A wet cobblestone square under the arches of an old red brick railway viaduct at night in the rain, lit by old iron street lamps. Six very different people wait there, each clearly recognisable by clothes and gear: a courier with a large insulated backpack, a nurse in a pale blue uniform under her open coat, a corporate employee in a sharp suit with glasses with cyan lenses, a young soldier in a grey-blue uniform with a light exoskeleton on his legs, a street mage in a hooded jacket with faint amber sigils of light around her fingers, and a mechanic in an oil-stained overall with a chrome cybernetic hand. Small floating holographic five-star icons hang above some of their heads. Above them a maglev train crosses the viaduct, its windows glowing.
```

### `images/chapters/sternlos-appendix-weapons.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7128, 7129, 7326, 7327. Used: 7327.

```
A wall rack of weapons in a cellar armoury at night, seen from the front. On the rack hang a compact pistol, a heavier black handgun, a pump shotgun, a compact submachine gun, a sleek experimental rifle with a glowing cyan barrel, a combat knife and a stun baton with a blue tip. A bald man of about fifty in a leather apron stands beside the rack and checks a pistol, looking down at it with a calm expression. Old brick walls, a workbench with plain unlabelled metal oil cans and cleaning rags, a single caged bulb and a teal neon tube on the wall.
```

### `images/chapters/sternlos-appendix-weaponmodifications.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7130, 7131, 7328, 7329. Used: 7329.

```
Close-up of a gunsmith's workbench at night. Two gloved hands mount a long black suppressor and a compact scope onto a smooth matte black assault rifle that lies in a padded cradle, no face is in the picture. Around it lie small parts: a laser sight that throws a thin red beam across the table, a folding stock, spare springs, screws in a magnetic tray and a small precision screwdriver. A magnifying lamp with a ring of white light hangs over the work. Behind, out of focus, bare old brick walls, a rack of tools and a teal neon tube.
```

### `images/chapters/sternlos-appendix-riotgear.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7132, 7133, 7310, 7311, 7362, 7363. Used: 7363.

```
A changing room of a private security company at night. A woman of about thirty with a tight braid pulls the straps of a black armoured vest tight over a grey hoodie, her face serious and her mouth closed. On the bench beside her lie a helmet with a tinted visor, armoured gloves and shin guards. In the open locker behind her hangs a long coat with a lining of armour plates and a heavy grey-blue combat helmet. A row of plain grey metal lockers without labels, bare concrete walls, cold white ceiling lights, and a teal neon tube on the wall that tints the concrete.
```

### `images/chapters/sternlos-appendix-items.jpg`

Render 1056x1424, upscaled to 2592x3488 with denoise 0.3. Seeds tried: 7640 to 7657. Used: 7653.

```
Seen at an angle from above, a few clearly separate items five in all, lie side by side with space between them on a steel table in a cramped flat: a compact black portable computer with a small keyboard and one neatly coiled cable, a thick roll of silver duct tape, one chemical light stick, a straight plastic tube glowing green, one medical syringe with clear blue liquid, and a small glass cup of pale yellow vanilla pudding with a steel spoon beside it. Every item is whole, undamaged and has a simple, familiar shape. Behind the table, out of focus, the cramped flat with an unmade bed and a rain-streaked window, teal and magenta light from outside, a warm table lamp at the edge.
```

### `images/chapters/sternlos-appendix-spells.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7136, 7137. Used: 7137.

```
Close-up of the hands of a street mage above a wet wooden table in a squat at night, no face is in the picture. Between her hands hovers a small sphere of amber flame, and faint amber sigils of light drift in the air around it. On the table lie a stub of chalk, a circle of runes drawn in chalk, three burning candles in jars, a pigeon feather and a cheap tablet with a dark screen. Her sleeves are the cuffs of a dark hooded jacket. Behind, out of focus, mattresses, a graffiti-free brick wall and a window with rain.
```

### `images/chapters/sternlos-appendix-spellmodifications.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7138, 7139, 7350, 7351, 7384, 7385. Used: 7385.

```
A young street mage with dark curly hair and a nose ring sits cross-legged on a flat wet rooftop at night in the rain and shapes a ball of amber light between her hands. The light splits into three thin glowing spirals that wind around her arms, and a thin ring of plain amber light with small glowing dots turns slowly on the wet roof around her. She looks at the light with a calm, focused expression. Behind her, softened by rain and haze, the dark skyline of an old European city with a gothic church spire between smooth glass towers, lit only by many small windows and a teal and magenta glow from the streets below, without billboards or signs.
```

### `images/chapters/sternlos-appendix-bodymodifications.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7140, 7141. Used: 7141.

```
Close-up of cyberware laid out on a stainless steel table: a complete chrome cybernetic arm with visible pistons and cable bundles, a cybernetic eye with a ring of cyan light in the iris lying in a small dish, a slim black implant battery, a small socket with gold contacts and a prosthetic hand with matte black fingers. Surgical tools lie beside them on a blue cloth. Behind, out of focus, a clinic room with a surgical lamp and glass jars on shelves, lit by a teal neon tube.
```

### `images/chapters/sternlos-appendix-foes.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7142, 7143, 7352, 7353. Used: 7352.

```
An abandoned subway station at night with cracked, bare white tiled walls and flooded tracks, no posters and no signs. Over the tracks hovers a tall, thin figure of pale grey mist and light with long arms and no clear face, flickering like a broken hologram and trailing wisps like smoke. On the platform below, a pack of large rats with glowing amber eyes swarms over a broken delivery drone. A young hacker with a thin data cable plugged into a port at his temple backs away along the platform, holding up a small deck that shines on his face. Caged emergency lamps glow orange along the walls.
```

A wall sign with garbled script was blurred out with `magick -region 50x72+232+348 -blur 0x10 +region` on the raw render.


### `images/chapters/sternlos-appendix-vehicles.jpg`

Render 1056x1424, final 880x1184. Seeds tried: 7500, 7501, 7502. Used: 7501.

```
A rain-wet underground garage beneath an old brick building in a Westphalian town at night, seen at eye level along a row of parked vehicles like a showroom. In front a battered dark compact car with its bonnet open, next to it a black motorbike with a teal stripe, then a grey delivery van, and on a charging pad a parked delivery drone the size of a suitcase with four rotors. None of the vehicles has a number plate, badge or lettering. A mechanic of about fifty in an oil-stained grey overall with a chrome cybernetic hand leans over the open engine of the car with a hand lamp. Concrete pillars, puddles on the floor, cables along the low ceiling, a rolling tool cart, and a ramp at the far end that leads up into the rain. Teal and magenta neon tubes along the ceiling and warm sodium-orange work lamps light the garage, and a large screen on the wall shows a gleaming car under golden heavenly light, a pure painting without lettering.
```

The car's grille emblem and a small wall screen with text-like lines were blurred out with `magick -region 24x26+496+847 -blur 0x5 +region -region 58x42+399+613 -blur 0x6 +region` on the raw render. Seed 7502 was rejected for a number plate.

### `images/chapters/combat/fighter-sternlos.png`

The column-wide figure in the combat chapter (`\includegraphics[width=\columnwidth]{images/chapters/combat/fighter-\wbidentifier.png}`), like `fighter-nexus.png` and `fighter-phasesix.png`: one armed full-body figure, cut out, 832x1248 RGBA. A cut-out needs a plain backdrop, so this prompt does not use head and tail (their "edge to edge", wet surfaces and neon would fill the background). It was rendered with `render_frei.py` at 832x1248. Seeds tried: 7400, 7401, 7402, 7403. Used: 7401.

```
Photorealistic digital concept art for a near-future roleplaying game set in Europe in 2070, a highly detailed render with a slight painterly finish. People have real-looking faces, natural skin with pores and believable proportions. Full-body character design of a single runner standing in a combat-ready pose, seen from head to boots, the whole figure inside the frame with some space around it, on a plain flat pale grey studio background without any shadow, floor or scenery. A woman of about thirty with a short dark undercut and a determined face, her mouth closed. Her left arm is a chrome cybernetic arm with visible pistons and cable bundles. She wears glasses with cyan lenses, a dark teal rain jacket over a light black armoured vest, grey cargo trousers and heavy boots, and holds a compact matte black pistol in both hands, pointed down and to the side, her feet planted apart. Soft even studio light with a faint teal and magenta rim light on the edges of the figure, a crisp clean silhouette. No text, no lettering, no logos, no watermark, no signature, no frame.
```

gerion has the core "Remove Background" node, but no background-removal model is installed, and the other nodes (Bria, Recraft) are paid API nodes. The backdrop was therefore removed locally with `cutout.py`, run with `uv run --no-project --with numpy --with pillow --with scipy python cutout.py fighter_7401.png cut.png`. It takes the backdrop colour from the image border and flood-fills it from the border, also dropping enclosed backdrop pockets. Pixels within 2 px of the backdrop get a soft alpha from their distance to the backdrop colour, and the backdrop colour is subtracted from them, so there is no light halo on dark or light pages. Then `magick cut.png PNG32:images/chapters/combat/fighter-sternlos.png`.

```python
# cutout.py <in.png> <out.png>: remove a plain light studio background (flood fill from the border + soft, decontaminated edge)
import sys
import numpy as np
from PIL import Image
from scipy import ndimage
im=np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(np.float32)
H,W,_=im.shape
border=np.concatenate([im[0],im[-1],im[:,0],im[:,-1]])
bg=np.median(border,axis=0)
d=np.abs(im-bg).max(axis=2)
cand=d<22                                  # pixels close to the backdrop colour
lab,_=ndimage.label(cand)
edge_labels=np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]]))
bgmask=np.isin(lab,edge_labels[edge_labels>0])
# also drop enclosed backdrop pockets larger than 400 px
sizes=ndimage.sum(cand,lab,range(lab.max()+1))
pockets=np.isin(lab,[i for i,s in enumerate(sizes) if s>400 and i not in edge_labels and i>0])
bgmask|=pockets
alpha=np.where(bgmask,0.0,1.0)
# soft edge: pixels within 2 px of the background get alpha from their distance to the backdrop colour
near=ndimage.binary_dilation(bgmask,iterations=2)&~bgmask
alpha[near]=np.clip((d[near]-10)/40,0,1)
alpha=ndimage.gaussian_filter(alpha,0.6)*np.where(bgmask,0,1)+ndimage.gaussian_filter(alpha,0.6)*np.where(bgmask,1,0)
alpha=np.clip(alpha,0,1)
a=alpha[...,None]
rgb=np.where(a>0.02,(im-(1-a)*bg)/np.maximum(a,0.02),0)   # remove the backdrop colour from edge pixels
out=np.dstack([np.clip(rgb,0,255),alpha*255]).astype(np.uint8)
Image.fromarray(out,"RGBA").save(sys.argv[2])
print("bg",bg,"pockets",int(pockets.sum()))
```
