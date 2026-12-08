# Higgsfield Asset Library

All art was generated in this build session through the Higgsfield connector, verified (job reached `completed`, file downloaded and visually reviewed), optimised and bundled in the app.

- **Model:** `gpt_image_2_6` (GPT Image 2.6) — chosen for reference-image consistency and native transparent backgrounds.
- **Cost:** 0.25 credits per image or animation × 41 generations = **10.25 credits** (balance 56.5 → 46.25).
- **Consistency:** every Rai image uses the master (`92763f5f…`) as `image_references`.
- **Optimisation:** originals 1024 px PNG (~1.5 MB each) → WebP. Rai 512 px with alpha (~60 KB), chapters 960×537 (~60 KB), hero 880×1168 (~100 KB). Total bundled art ≈ 1.5 MB.

## Rai — mascot

Shared prompt prefix: *"Same tiger character Rai exactly as in the reference image (same proportions, fur colors, stripes, face, 3D cinematic style). State: … Transparent background, no shadow, no text."*

| Asset ID | File | Job ID | State direction | Used in |
|---|---|---|---|---|
| RAI-00 | `assets/rai/master.webp` | `92763f5f-17c4-4701-b6c5-815b1247b74f` | Master reference: full body, hands on hips, cream background | Reference only |
| RAI-01 | `assets/rai/idle.webp` | `8b74c770-4546-4877-a8d7-9379c7655b43` | Standing relaxed | Journey (current level), Profile |
| RAI-02 | `assets/rai/welcome.webp` | `14fb876c-641f-4827-a987-c59877232638` | Waving | Onboarding, splash icon |
| RAI-03 | `assets/rai/happy.webp` | `4221748b-8dc6-448b-82cd-6b0b15c18904` | Joyful, eyes closed | Practice saved, review done, evening |
| RAI-04 | `assets/rai/thinking.webp` | `9770a2d2-6ae6-4209-9465-fd1ad3bc7bec` | Paw on chin | Reflect step, Coach empty state, Goal Architect |
| RAI-05 | `assets/rai/focus.webp` | `f63b607e-a764-4134-927c-4b8dffcaa405` | Arms crossed, determined | Focus timer, weekly priority, building program |
| RAI-06 | `assets/rai/celebrate.webp` | `5510614a-eada-4086-8bd2-bab92e56b872` | Jumping, arms up | Level complete |
| RAI-07 | `assets/rai/levelup.webp` | `43098005-afbe-47ef-932a-4fc0cfb38260` | Holding a gold star | Every 5th level, program complete |
| RAI-08 | `assets/rai/encouraging.webp` | `9b5305f7-9f1c-4490-a025-f1c5fc36d5be` | Thumbs up | "Remember this", onboarding, account |
| RAI-09 | `assets/rai/breathing.webp` | `cb9fa5ba-2f73-41aa-b592-e3a94d6f09ab` | Meditating | Mind Studio, timers, out-of-hearts screen |
| RAI-10 | `assets/rai/comeback.webp` | `a63d2fd1-6b46-49f9-be02-80d5649d4903` | Arms open | Return after 3+ days away |

Master prompt: premium 3D cinematic tiger, stylised but not babyish, orange gradient fur (#FFC97A→#FF9E2C→#EE7A12), brown stripes (#5B3A28), white muzzle, pink nose (#E5566F), amber eyes; intelligent, kind, determined, slightly playful; no clothing, text or logo; flat cream background.

### Rai — looping animations

Generated as native animated GIFs (12 frames, 384×384, transparent) with the master as reference, then converted to animated WebP (~110 KB each, 1.1 MB total). Shown with `expo-image`; the still image of the same state is used when the OS "Reduce Motion" setting is on.

| Asset ID | File | Job ID | Motion | Used in |
|---|---|---|---|---|
| ANI-01 | `assets/rai/anim/idle.webp` | `0f72052f-c993-405d-9d79-4436ca58948b` | Breathing, blink, tail sway | Profile, default state |
| ANI-02 | `assets/rai/anim/wave.webp` | `80dab929-5449-4709-89f4-92009d442673` | Waving hello | Onboarding |
| ANI-03 | `assets/rai/anim/celebrate.webp` | `b96f9443-aff2-467a-9ae5-51cc9bb547c6` | Crouch and victory jump | Level complete |
| ANI-04 | `assets/rai/anim/walk.webp` | `31a242e7-0374-45e6-ad7d-3ce139601d00` | Marching forward | Journey (current level), building the program |
| ANI-05 | `assets/rai/anim/clap.webp` | `5007e6bf-bdbe-4911-a034-69aad5a65470` | Clapping | Correct answer, practice saved |
| ANI-06 | `assets/rai/anim/thinking.webp` | `8dbc323a-66f4-49d2-9a14-948af3a7f98e` | Tapping chin | Reflect step, coach, evidence nudge |
| ANI-07 | `assets/rai/anim/breathing.webp` | `35410085-fbb6-4c0b-983c-6c0b4de89cc1` | Meditating, slow breath | Mind Studio, timers |
| ANI-08 | `assets/rai/anim/levelup.webp` | `f5247c51-c1d3-4527-ab3f-94706846742d` | Raising a gold star | Every 5th level |
| ANI-09 | `assets/rai/anim/cheer.webp` | `fb1db47c-81f1-4a0e-9c82-fd39db11d503` | Beckoning "come on" | Today's nudge when the level is not done |
| RAI-11 | `assets/rai/point.webp` | `9d924009-fbae-466a-8a8c-0532a8c680e8` | Still: pointing ahead | Reduce-motion fallback for ANI-09 |
| ANI-10 | `assets/rai/anim/oops.webp` + still `rai/oops.webp` | `1d4f9390-8f2c-463e-b1f9-c2b1891a30c4` | Kind "oops": scratches head, shrugs, nods | Wrong answer (feedback panel) |
| ANI-11 | `assets/rai/anim/fire.webp` + still `rai/fire.webp` | `b6562b56-1059-4f65-9272-1db3bf9fe28e` | Holds a flickering flame, bounces | Daily streak screen |
| ANI-12 | `assets/rai/anim/combo.webp` + still `rai/combo.webp` | `03138079-d0c6-4f33-b89a-fafa41ca39be` | Happy hop-and-spin dance | Feedback panel at 3+ answers in a row |
| ANI-13 | `assets/rai/anim/thumbs.webp` + still `rai/thumbs.webp` | `9a50e077-649d-4f03-ba59-8671a50337b4` | Thumbs up with a wink | Animated version of the "encouraging" state |

ANI-10 to ANI-13 were made with `gpt_image_2_6`, `output_format: gif`, 12 frames at 80–90 ms, transparent, with RAI-00 as the reference, at 0.75 credits each (3 in total; balance 9.25 → 6.25). Each loops back to its start pose; the still is a key frame upscaled to 512 px for Reduce Motion.

Generated but not used: a blink frame (`e8464055…`) and a still clapping pose (`432ec0ee…`), superseded by the animations.

States without a frame animation (focus, encouraging, comeback) use their still with a soft code-driven bob (`src/components/Rai.tsx`). No Rive/3D rig exists — a static image cannot be turned into one automatically.

## Chapter environments (16:9)

Shared prefix: *"Stylized 3D cinematic landscape illustration, soft warm palette of cream, peach, apricot orange and sky blue, gentle volumetric light, minimal, calm, premium, no people, no animals, no text."*

| Asset ID | File | Job ID | Metaphor | Chapter |
|---|---|---|---|---|
| CH-01 | `chapters/c01.webp` | `11e99b8b-cc4f-441f-ba39-9f208eb6f25d` | Seven glowing stepping stones on a lake | 1 Seven ingredients |
| CH-02 | `chapters/c02.webp` | `014fae58-796b-4ea5-b5e9-2927220f8663` | Bright path over rolling hills | 2 Mental laws |
| CH-03 | `chapters/c03.webp` | `f8a2f278-5df9-4258-aed6-81384006c35c` | Peak mirrored in a still lake | 3 Self-concept |
| CH-04 | `chapters/c04.webp` | `caa7da19-728a-4000-bb41-33b079341167` | Lighthouse, storm clearing | 4 Responsibility & emotions |
| CH-05 | `chapters/c05.webp` | `c914e4c5-531e-474d-b2a9-8de953664b4a` | Bridge over a misty canyon | 5 Worry, change, habits |
| CH-06 | `chapters/c06.webp` | `1df420ed-7945-49cc-9bb3-95f1739d3654` | Terraced garden with sprouts | 6 Programming the mind |
| CH-07 | `chapters/c07.webp` | `009aaead-5ad1-44e4-bce8-fe1263fd1cb6` | Reading bench under a tree | 7 Learning & relaxing |
| CH-08 | `chapters/c08.webp` | `5c32114d-f2ea-4b68-b62f-d88f442f64e8` | Trail to a summit flag | 8 Goals |
| CH-09 | `chapters/c09.webp` | `e2fbbdf1-a071-406c-ab30-bd24e656f10e` | Lantern-lit stairway | 9 Time & execution |
| CH-10 | `chapters/c10.webp` | `43e31b7a-79e8-44fe-a2b9-f24617075812` | Starlit lake at dawn | 10 Creativity & intuition |
| CH-11 | `chapters/c11.webp` | `459e7e15-8b0b-41fc-aea8-7f2362ecf30c` | Meadow trail and stream | 11 Health, energy, stress |
| CH-12 | `chapters/c12.webp` | `b9c1229d-6d7e-457e-9f90-2693b8fa9ce2` | Hilltop home, open horizon | 12 Relationships & purpose |

Used on the Journey chapter headers and the first card of each level.

## Onboarding and store

| Asset ID | File | Job ID | Description | Used in |
|---|---|---|---|---|
| ONB-01 | `assets/onboarding/hero.webp` | `222aa30d-077b-45b2-9529-9bdc5a9a0611` | Rai on a hilltop facing a sunrise and a winding path (3:4) | Onboarding splash |
| APP-01 | (replaced) | `a6999e06-86fd-46d5-958c-95a61a46c69e` | First icon: Rai's face on an orange gradient | Superseded by APP-02 |

### App icon and logo (second pass)

| Asset ID | File | Job ID | Description | Used in |
|---|---|---|---|---|
| APP-02 | `assets/icon.png`, `assets/brand/ios-icon-1024.png` | `0f610957-1f91-410e-90ab-3ab68e18ef66` | Rai's head, front view, sunrise glow on an orange gradient. 1024×1024, opaque, square (iOS applies its own mask) | iOS icon, default icon; derived: `favicon.png`, `brand/android-play-store-512.png` |
| APP-03 | `assets/android-icon-foreground.png` | `7860546e-c319-4b2c-98f2-dca763deafd8` | Rai's head on transparency, rescaled so all artwork sits inside Android's 66/108 safe circle | Android adaptive icon foreground; derived: `android-icon-monochrome.png` (themed icons), `splash-icon.png` |
| APP-04 | `assets/android-icon-background.png` | — (drawn in code) | Orange gradient with a soft glow | Android adaptive icon background |
| APP-05 | `assets/brand/icon-alt-1024.png` | `9c78f7de-1029-498d-9020-e4ffe6c6c6c5` | Alternate: Rai in three-quarter view looking up, rising sun | Not wired in; candidate for store art or an alternate icon |
| APP-06 | `assets/brand/logo-lockup.png` | `814b0fee-0815-4bdb-b5bd-8f7b28ccd3cf` | Icon + "NEXTME AI" wordmark + tagline on cream | Store listing, splash, documents |

`assets/brand/icon-preview.jpg` shows the icon under the iOS mask and the Android circle, squircle and themed treatments, down to 29 px.

### 3D icon set (Design 2.0)

26 illustrations that replace emoji in the interface (practices, tools, rewards, empty states). Model `gpt_image_2_6`, 1:1, 1K, `background: transparent`. Every icon after the first passed the anchor (ICO-01) as `image_references`, so they share one material, light and palette. Prompt template:

> Same icon family and exact rendering style as the reference image (soft glossy clay-like 3D, rounded friendly shapes, warm orange, peach and cream palette with a small teal accent, gentle top-left studio light). A single object: **&lt;object&gt;**. Centered, filling about 80% of the canvas. Transparent background, no ground shadow, no text, no frame, no extra objects.

Each one was checked on cream and on the dark ground before use. `scripts/make-icons.py` trims and centres the renders and writes them as 256 px WebP (340 KB in total). **Cost: 26 × 0.25 = 6.5 credits** (balance 46.25 → 39.75).

| Asset ID | File | Job ID | Object |
|---|---|---|---|
| ICO-01 | `assets/icons/meditation.webp` | `b2714d9f-2419-47ff-a12b-c9be4cfc73be` | Lotus with teal leaves; **style anchor** for the whole set |
| ICO-02 | `assets/icons/gratitude.webp` | `23c64397-f218-49e7-8084-055af07c2c0a` | Plump heart with a golden sparkle |
| ICO-03 | `assets/icons/breathing.webp` | `8dbf07a1-ea0c-49b5-b7d8-a188e37d5dc4` | Breeze swirl in cream and teal |
| ICO-04 | `assets/icons/silence.webp` | `3c087204-b8e4-48c9-974a-9a0e019dc0ac` | Stacked zen stones with a leaf |
| ICO-05 | `assets/icons/affirmations.webp` | `5015cbdb-7278-49cf-8ebb-eff3b3135894` | Speech bubble with a sparkle star |
| ICO-06 | `assets/icons/visualization.webp` | `54b58483-be25-43d4-96aa-8c9dbc40e6c1` | Eye with a star highlight |
| ICO-07 | `assets/icons/worry.webp` | `73b72b35-c859-4fb0-b101-ea3e1d572fc5` | Cloud with the sun rising behind it |
| ICO-08 | `assets/icons/beliefs.webp` | `135a80e5-61f0-4ea3-9b73-b4f9c57eb6cb` | Magnifying glass |
| ICO-09 | `assets/icons/seven.webp` | `3b58a796-7bad-4b8e-977a-ee20384ba70d` | Puffy question mark |
| ICO-10 | `assets/icons/mindstorm.webp` | `eadcc4ef-eb2f-4c4c-9987-5ea15f30e82b` | Glowing light bulb |
| ICO-11 | `assets/icons/forgive.webp` | `a33bb071-8dcb-472f-9b25-18828f2843d1` | Dove with a leaf twig |
| ICO-12 | `assets/icons/responsible.webp` | `3fdc0ee5-f7c8-4738-998d-54286f452d27` | Pocket compass |
| ICO-13 | `assets/icons/written-goals.webp` | `c1e375e8-cf4c-48ba-84d6-1fdd0b274461` | Notebook with a pencil |
| ICO-14 | `assets/icons/mental-diet.webp` | `3e835e7b-d9cc-4e13-93d4-8589e9920b28` | Bowl with an orange and leaves |
| ICO-15 | `assets/icons/goal.webp` | `456cedc3-ab96-418f-87be-4dbc708d073e` | Target with an arrow in the bullseye |
| ICO-16 | `assets/icons/habits.webp` | `78438291-6d65-4e22-870e-3dd794da83b3` | Sprout in a pot |
| ICO-17 | `assets/icons/review.webp` | `2b849a7c-1342-49bf-a2a2-390ffbf6b712` | Rising bar chart with an arrow |
| ICO-18 | `assets/icons/future.webp` | `67bc7087-e73a-401f-b7b3-8fe141553670` | Telescope with a star |
| ICO-19 | `assets/icons/vault.webp` | `12c5523b-5cc1-45c4-adfd-a25254409a1d` | Stack of three books |
| ICO-20 | `assets/icons/evening.webp` | `e3067ebf-8b29-48c6-82cf-5db366b947b5` | Crescent moon with stars |
| ICO-21 | `assets/icons/flame.webp` | `7c69dd3b-121c-411a-bdf2-fe08bd362531` | Layered flame (streak) |
| ICO-22 | `assets/icons/gem.webp` | `133e789f-8d2b-4514-96cd-c39a491da379` | Teal gem (XP) |
| ICO-23 | `assets/icons/trophy.webp` | `96745f98-0895-4406-81cb-d4df0ef3309f` | Golden trophy (levels, all done) |
| ICO-24 | `assets/icons/star.webp` | `1a8ddc1e-7afb-4198-89ee-4a8e760a6f4e` | Puffy gold star (takeaway) |
| ICO-25 | `assets/icons/shield.webp` | `11ab1a94-c8ae-4bd1-b78b-676e3fe5661d` | Teal shield with a check (evidence, account) |
| ICO-26 | `assets/icons/focus.webp` | `d76605c4-c70a-472e-aa30-47b5a5cd4060` | Hourglass (correct answers stat) |

### Cinematic clips (Sound & Motion 2.0)

Image-to-video, 4 s, silent (the app's own sounds carry each moment). Encoded to H.264 with no audio track and `+faststart`, 600–640 px, CRF 26: **0.81 MB for all three**. They play muted through `expo-video`, never interrupt the user's music (`audioMixingMode: mixWithOthers`), and fall back to a poster still under Reduce Motion.

| Asset ID | File | Job ID | Model · settings | Source frame | Used in | Cost |
|---|---|---|---|---|---|---|
| CLIP-01 | `assets/clips/welcome.mp4` | `0a442372-97ed-44ca-b5a2-a40c5c5fa5e7` | `wan2_7`, 4 s, 720p, 3:4, start **and** end frame = ONB-01 so it loops | ONB-01 | Onboarding splash, looping behind the headline | 6 |
| CLIP-02 | `assets/clips/unlock.mp4` + `unlock-poster.webp` | `61c6a90f-33d7-4e30-9859-d6ace1b7a7dc` | `kling3_0` std, 4 s, 1:1, sound off | IMG-01 | Completion screen of the last level of chapters 1–11 ("Chapter N unlocked") | 6 |
| CLIP-03 | `assets/clips/complete.mp4` + `complete-poster.webp` | `18a7bad5-2820-4ab5-82e1-bd42b39415ef` | `kling3_0` std, 4 s, 1:1, sound off | RAI-07 | Completion screen of level 117 (program finale) | 6 |
| IMG-01 | (input only) | `7b012f5c-702a-4dc7-ae39-86ec794106b5` | `gpt_image_2_6`, 1:1, refs RAI-06 + RAI-00 | — | Opaque cream start frame for CLIP-02 | 0.25 |
| — | rejected | `e5a8d2e5-ea34-4af2-82db-dded0df063b7` | `kling3_0` from RAI-06 | RAI-06 | Rejected: RAI-06 is transparent, the model read it as black; the clip hard-cut from black to a cream studio and Rai drifted off-model | 6 |

Post-processing: CLIP-01's first and last frames still differed slightly, so its last 0.5 s is crossfaded into its first 0.5 s (3.5 s seamless loop). CLIP-03 opens dark and flares to gold, which reads as the star lighting the scene, so it was kept. Prompts are stored with each job in Higgsfield; the gist is in the table.

## Not generated yet (prompts ready)

| Asset | Why not yet | Direction to use |
|---|---|---|
| Onboarding concepts 2–5 (decisions, growth, habits, action) | Onboarding uses Rai's states instead; one hero was enough for a < 2 min flow. | Same 3:4 style as ONB-01 with the master reference. |
| Store screenshots frames, launch cover, social creatives | Depend on final store copy and device frames. | Compose real app screenshots (`docs/screenshots/`) over CH-08 / ONB-01. |
| Splash at full resolution | `splash-icon.png` is a 400 px derivative of RAI-02. | Regenerate RAI-02 at 2k if a larger splash is wanted. |

## Sounds (Sound 3.0, "playful game")

Nineteen sounds in `assets/sounds/`, built in about 2 s by `python3 scripts/make-sounds.py` (add `--sfx <folder>` to use the Higgsfield bowl for the meditation bell). You can audition every sound on the sound board artifact.

**Direction (user feedback after Sound 2.0):** "like the Duolingo or Mario Bros sounds, not the same but something similar". The set is now fully synthesised in two voice families that share one tuning and one small "arcade room" (slap echo plus a tiny reverb):
- **Chip voices:** band-limited pulse (12.5/25/50 % duty) and triangle waves, pitch bends, rapid arpeggios, triangle bass and noise drums. This is the retro-platformer feel.
- **Pluck voices:** rounded sine/triangle plucks that spring up into the note, with a soft bell partial. This is the bright learning-app feel.

All melodies are original. The intervals those games' signature sounds are known for (for example a coin's rising fourth) are avoided: check rises a fifth, XP is a major-triad blip, level-up is a scale run rather than a chord glissando, and the fanfares are new tunes.

| Sound | Character | Where it plays |
|---|---|---|
| tap | bubbly pop (sine drop 1.1 kHz → 520 Hz) | every press |
| select | springy chip blip | choosing an answer or chip |
| card | little triangle swoop | next lesson card |
| check | two-note chip tick (C6 → G6) | habits, priorities |
| correct | happy C-E-G pluck arpeggio, ringing top note + sparkle, chip body | right answer |
| wrong | soft comic "bwoop" down a fourth with a droopy slide | wrong answer |
| xp | coin-style G6-B6-D7 blip with vibrato | evidence logged |
| nudge | friendly "boop-bip" | coach answers |
| complete | 8-bit fanfare: run up, bounce, held C chord, triangle bass, kick/snare | level complete |
| levelup | power-up scale run into a shining tremolo chord | every 5th level |
| streak | flame whoosh + rising chip sweep + bright ting | first completion of the day |
| unlock | two curious notes, then a sparkling A-major rise | chapter unlocked |
| celebrate | original ~2.5 s victory fanfare (lead, chords, bass, drums) | program finale |
| correct2, correct3 | the correct arpeggio two and four semitones higher | 2nd and 3rd+ correct answer in a row (combo pitch rise) |
| combo | quick chip trill into a bright ding | 3, 5, 10… answers in a row |
| heart | soft deflating pop | a heart is lost |
| tally | tiny chip tick | each step of the XP, accuracy and streak count-ups |
| bell | Higgsfield singing bowl with decay (`4e2c59be-3b40-44ff-b78b-f038864fa6da`); synthesised bowl as fallback | meditation and focus timers |

Processing: DC removed, silent tail trimmed, loudness set per role (taps quietest, finale loudest), soft-limited to ≤ −3.7 dBFS peak in practice, MP3 112 kbps. Measured: every sound starts within 2 ms, except streak, whose whoosh swells in over ~50 ms and plays 1.1 s after the moment anyway. There is essentially no energy above 16 kHz (≤ 0.7 %), so no harsh aliasing. The Higgsfield sound-effect renders from Sound 2.0 (jobs listed in git history) are no longer used, apart from the bell.

Total spent on Sound & Motion 2.0: **30.5 credits** (balance 39.75 → 9.25).
