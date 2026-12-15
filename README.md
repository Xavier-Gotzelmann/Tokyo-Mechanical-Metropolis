# TOKYO — A Mechanical Metropolis

[![Watch TOKYO — A Mechanical Metropolis on YouTube](docs/images/youtube-banner.jpg)][youtube]

**A 96-second film about a city built by a clockmaker.** A red tooth on a brass wheel sets Tokyo Bay in motion. By the time the mechanism winds down, the streets have unfolded, a pagoda has risen one roof at a time, and Tokyo Skytree stands above the city.

[**Watch on YouTube**][youtube] &nbsp; · &nbsp; [Download MP4 · 367 MB][movie] &nbsp; · &nbsp; [Blender ZIP · 162 MB][blend] &nbsp; · &nbsp; [Release and checksums][release]

**Blender Cycles** · **1920 × 1080** · **24 fps** · **2,304 frames** · **Original stereo score**

[**Original project prompt**](docs/original-prompt.md) · [Explore the shots](#the-route) · [Open in Blender](#open-in-blender) · [Render one frame](#render-one-frame) · [Make the film](#make-the-film) · [Production figures](#production-figures) · [Credits](CREDITS.md)

## The route

The camera changes scale with the machinery. A gear seen close up becomes a submerged dial. A billboard fills the lens with a red sun, which becomes the center of the next mechanism. Halfway through, a pullback shows how all eight locations sit on the same map.

| Start | Length | Shot generator | What to watch for |
|:---|---:|:---|:---|
| 00:00 | 4 s | [Winder](work/Tokyo/Source/winder.py) | A crimson index passes the crank and carries the eye to the next wheel. |
| 00:04 | 8 s | [Tokyo Bay](work/Tokyo/Source/bay.py) | A submerged register lifts as the pylons and deck of Rainbow Bridge rise. |
| 00:12 | 10 s | [Tokyo Tower](work/Tokyo/Source/tower.py) | Four hinged feet brace the extending lattice and antenna. |
| 00:22 | 10 s | [Shibuya](work/Tokyo/Source/shibuya.py) | Eight moving sectors seat five crossings before the little figures set off. |
| 00:32 | 10 s | [Shinjuku](work/Tokyo/Source/shinjuku.py) | Twin towers telescope above a rotating forecourt. Look for the Cocoon Tower. |
| 00:42 | 6 s | [Atlas](work/Tokyo/Source/atlas.py) | The skyline shrinks into a pin on an engraved street map. |
| 00:48 | 9 s | [Imperial Palace](work/Tokyo/Source/palace.py) | Two stone arches rise from the moat. The camera passes beneath one. |
| 00:57 | 10 s | [Akihabara](work/Tokyo/Source/akiba.py) | Shop signs turn into place and a passing train fills the frame. |
| 01:07 | 10 s | [Asakusa](work/Tokyo/Source/asakusa.py) | Wooden roof sections unfold, followed by the five tiers of the pagoda. |
| 01:17 | 12 s | [Tokyo Skytree](work/Tokyo/Source/skytree.py) | Steel ribs and circular observation decks rise over the night map. |
| 01:29 | 7 s | [Seal](work/Tokyo/Source/seal.py) | Brass doors reveal the title and the rosette from the opening. |

| Tokyo Bay | Shibuya |
|:---:|:---:|
| ![Rainbow Bridge and a clock emerging from the water](docs/images/bay.jpg) | ![Miniature pedestrians crossing the five assembled zebra paths](docs/images/crossing.jpg) |
| **The winding mechanism** | **Asakusa** |
| ![The red index and brass chapter ring](docs/images/clock.jpg) | ![The vermilion gate, folded roofs and lantern at Asakusa](docs/images/temple.jpg) |

## Open in Blender

![Tokyo Tower rising from a miniature city of brass and wood](docs/images/tower.jpg)

1. Download [Tokyo-Blender.zip][blend] from the release. Extract the entire archive.
2. Open `work/Tokyo/Scenes/tower.blend` in **Blender 5.2.3 LTS**. Keep the neighboring `Assets` directory in place so Blender can resolve the textures, fonts and studio lighting.
3. Switch to the camera with **Numpad 0** if needed. Scrub to frame **28** for the pivots, **106** for the observation deck or **192** for the assembled tower. Press **F12** to render a still.
4. Open another file in `Scenes` to explore the next location. The filenames match the Python modules in the table.

Each shot has its own local timeline, camera, lighting and scale. Eleven scenes form the edit. The other two, `limb.blend` and `lid.blend`, contain transparent foreground elements. The score, final color treatment, transitions and closing attribution are added after rendering. The [MP4][movie] contains the complete edit.

**Editing tip** — Save experiments in a separate copy. The render controller uses saved scenes when available. A rebuild with `save=true` can replace a saved scene, and existing rendered frames are reused until explicitly replaced or moved.

## From map to miniature

![Engraved city map with gold streets and landmarks on a circular instrument](docs/images/dial.jpg)

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), via [BBBike](https://download.bbbike.org/osm/bbbike/Tokyo/). The [source record](docs/map-source.json) includes the download digest.

The production indexed **882,542 geographic features**, including **710,219 building footprints**, **145,176 road segments** and **6,181 rail segments**. Of the building records, 252,167 carried height or floor-count information. Heights elsewhere are estimates. Distant geometry is simplified, and the featured buildings have custom models and exaggerated mechanical proportions.

[Coordinates](work/Tokyo/Source/coordinates.py) projects longitude and latitude into local metres around 139.75° E, 35.68° N. [Extraction](work/Tokyo/Source/extract.py) indexes geometry in SQLite. [District processing](work/Tokyo/Source/districts.py) clips and simplifies it into nine compressed [map files](work/Tokyo/Atlas). A checkout already includes these files. You can render without downloading the city again.

## Render one frame

The scripted workflow was built on **Windows x64** with **PowerShell 7**, **Python 3.12**, **Blender 5.2.3 LTS** and an NVIDIA GPU with an OptiX-capable driver. Blender uses its own Python 3.13 interpreter. The full edit also needs `ffmpeg` and `ffprobe` on PATH, with libx264, AAC and the zscale filter available. The closing credit uses Windows' Segoe UI.

Run the following from PowerShell. If Blender is already on PATH, omit the line setting `TOKYO_BLENDER`. Otherwise substitute your installation path.

```powershell
git clone https://github.com/Xavier-Gotzelmann/Tokyo-Mechanical-Metropolis.git
Set-Location Tokyo-Mechanical-Metropolis
$env:TOKYO_BLENDER = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
$env:PYTHONUTF8 = '1'
.\setup.ps1

$py = '.\.venv\Scripts\python.exe'
$src = 'work/Tokyo/Source'
& $py "$src/call.py" inspect_blender
& $py "$src/call.py" shot '{"plate":"bay","stage":"layout","frames":"32"}'
```

Open `work/layout/bay/0032.png`. The nameplate should be sliding into view above the gear. This 854 × 480 preview checks the map, assets, Blender, device selection and the local MCP connection before a long render.

[Setup](setup.ps1) creates a virtual environment, installs [Python dependencies](requirements.txt), places Blender-specific wheels in `work/bpydeps`, downloads the two typefaces and generates the surface maps and HDR light probe. The initial setup requires internet access. To use the release scenes instead of rebuilding them, extract the Blender ZIP at the repository root so the two `work` folders merge. Use `"use_scene":true` in the shot request to load a saved scene.

### Camera and material tests

```powershell
& $py "$src/call.py" list
& $py "$src/call.py" health
& $py "$src/call.py" shot '{"plate":"tower","stage":"look","frames":"28,106,192"}'
& $py "$src/call.py" shot '{"plate":"shibuya","stage":"layout","frames":"36:108:6"}'
```

Frame numbers start at one within each shot. A range includes both endpoints when the step lands on the last frame. Add `"force":true` to rerender an existing selection. Use `"stage":"build","save":true` to generate an editable scene without rendering it.

| Stage | Image size | Sample cap | Purpose |
|---|---|---:|---|
| `layout` | 854 × 480 | 5 | Blocking, travel and timing |
| `look` | 1280 × 720 | 16 | Lighting, focus and materials |
| `proof` | 1920 × 1080 | 24 | Composition at delivery size |
| `hd` | 1920 × 1080 | 112 | Final 16-bit PNGs with adaptive sampling |

The [MCP server](work/Tokyo/Source/studio_mcp.py) runs locally over standard input and output. [The client](work/Tokyo/Source/call.py) launches it for each command. No web service or API key is needed.

## Make the film

Use the same PowerShell session as above, or redefine `$py`, `$src` and the environment variables first. Allow about **45 GB of free space** for a fresh HD run including temporary files and safety headroom. Plan for several hours on laptop hardware. Check the single-frame results first.

### 1. Render the picture

```powershell
& $py "$src/expose.py"
```

The [controller](work/Tokyo/Source/expose.py) builds missing scenes and renders batches of up to 72 frames. It verifies saved PNGs and skips valid frames when restarted. There are 2,304 timeline frames and 37 transparent foreground frames, so completion means **2,341 files**. The full edit needs both sets.

In a second PowerShell window at the project root, run `.\.venv\Scripts\python.exe work/Tokyo/Source/expose.py status`. Time estimates improve as each shot accumulates measurements. A cold start has no timings.

To pause at a frame boundary, create `work/HOLD` with `New-Item -ItemType File work/HOLD`. Remove that marker with `Remove-Item -LiteralPath work/HOLD` to resume. If the controller has exited, run `expose.py` again. Keep one render controller active at a time.

[Hardware monitoring](work/Tokyo/Source/safety.py) checks AC power, available memory, disk space and GPU temperature. On the production machine it held new work after three consecutive readings at or above 79°C or a single reading of 82°C. Work could resume at 71°C. These are project settings for the original laptop. The controller expects NVIDIA temperature telemetry and uses Windows power APIs.

### 2. Build the score and effects

```powershell
& $py "$src/orchestra.py"
& $py "$src/bow.py"
& $py "$src/stringswind.py"
& $py "$src/pavilion.py"
& $py "$src/foley.py"
& $py "$src/mixdown.py"
```

The first command downloads a selection of 744 instrument recordings and the license listed in [the sample manifest](work/sound/tree.json). If a download fails, rerun it before continuing. Recordings are cached locally. The other scripts write 11 stems and mix them into `work/soundtrack.wav` at 48 kHz, 24-bit stereo.

At 120 BPM, one quarter note spans 12 frames. Listen for the change from metallic catches to dry wooden joints as the train clears Asakusa. The final lock lands just before the brass doors reopen.

### 3. Grade, inspect and export

```powershell
& $py "$src/finishing.py"
& $py "$src/delivery.py" master
```

[Finishing](work/Tokyo/Source/finishing.py) combines the foreground renders, trims the color, adds the closing attribution and writes uncompressed YUV frames under `work/graded`. [Delivery](work/Tokyo/Source/delivery.py) encodes H.264 and AAC, verifies stream metadata, compares every decoded frame with the graded input and checks the audio against the mix.

Review `work/Tokyo1080.work.mp4` and check that the console reports **Passed QA**. Then move the verified file into its final location with the following command.

```powershell
& $py "$src/delivery.py" deliver
```

The finished file is `outputs/Tokyo.mp4`. Keep a previous delivery elsewhere before exporting a different cut.

### Optional · Regenerate the geography

The checked-in extracts preserve the layout used in the film. For a new survey, use a separate checkout and run these commands in order.

```powershell
& $py "$src/acquire.py"
& $py "$src/extract.py"
& $py "$src/districts.py"
```

This downloads the current Tokyo snapshot, recreates the SQLite tables and replaces the district extracts. The upstream map changes over time. Rebuild saved scenes and move aside stale renders when switching surveys.

## Inside the project

| Area | Where to start |
|---|---|
| Timing and geography | [Shot lengths, scales and survey centers](work/Tokyo/Source/plan.py) |
| Geometry | [Mesh construction](work/Tokyo/Source/bench.py), [wheels and bearings](work/Tokyo/Source/mechanisms.py), [architectural components](work/Tokyo/Source/architecture.py) |
| Surfaces | [Procedural texture generation](work/Tokyo/Source/substrates.py) and [material definitions](work/Tokyo/Source/finishes.py) |
| Camera | [Curves and mechanical timing](work/Tokyo/Source/choreography.py) and [lighting](work/Tokyo/Source/photography.py) |
| Transitions | [Passing dial](work/Tokyo/Source/limb.py), [doors](work/Tokyo/Source/lid.py) and [compositing](work/Tokyo/Source/opticals.py) |
| Sound | [Score](work/Tokyo/Source/score.py), [mechanical cues](work/Tokyo/Source/foley.py) and [mix](work/Tokyo/Source/mixdown.py) |
| Render settings | [Blender entry point](work/Tokyo/Source/stage.py) and [batch runner](work/Tokyo/Source/reel.py) |

### A detail to look for

In the first Tokyo Bay render, the rising nameplate passed through a turning gear. The revised carriage lifts behind the dial, slides over the teeth and settles on two posts. The [bay generator](work/Tokyo/Source/bay.py) checks the animated clearance at eight points per frame during that movement. The fix required 44 new HD frames, including a frame used to verify the join. The rest of the shot stayed intact.

## Production figures

Recorded on an Intel Core i7-13700HX laptop with 16 GB of RAM and an 8 GB NVIDIA GeForce RTX 4060 Laptop GPU using OptiX. Timings are specific to that machine.

| Measurement | Production result |
|---|---:|
| Blender scenes | 11 shots + 2 transition elements |
| Objects across scene files | 1,760 |
| Source mesh faces across all scenes | 3,723,903 |
| Rendered images including tests, revisions and retakes | 6,769 |
| HD renders including retakes | 2,385 |
| Accumulated HD rendering time | 6 h 59 min |
| Highest recorded GPU temperature | 73°C |
| Finished HD frame storage | 22.2 GB |
| Encoded picture | H.264 High, Rec. 709, 24 fps |
| Encoded sound | AAC stereo, 48 kHz, −15.4 LUFS, −1.6 dBTP |
| Verified playback length | 96.000 s for both streams |

The checkout omits raw GIS downloads, the database, full instrument library, rendered frame sequences, local environments, temporary review files and machine logs. The film and editable scenes are [separate release downloads][release]. Dependency updates, driver differences and fresh map data can affect a new render.

## Credits and reuse

Created by **[Xavier-Gotzelmann](https://github.com/Xavier-Gotzelmann)** with OpenAI Codex. See [credits and rights](CREDITS.md) for OpenStreetMap and BBBike attribution, typeface licenses, audio sources and terms covering the original work.

[youtube]: https://youtu.be/9H3c9q9AiIs
[movie]: https://github.com/Xavier-Gotzelmann/Tokyo-Mechanical-Metropolis/releases/download/v1.0.0/Tokyo.mp4
[blend]: https://github.com/Xavier-Gotzelmann/Tokyo-Mechanical-Metropolis/releases/download/v1.0.0/Tokyo-Blender.zip
[release]: https://github.com/Xavier-Gotzelmann/Tokyo-Mechanical-Metropolis/releases/tag/v1.0.0
