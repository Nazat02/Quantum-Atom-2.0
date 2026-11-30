<div align="center">

<img src="images/hero-blue.jpg" alt="Quantum Atom 2.0 on a laptop and a phone, blue Glass theme" width="100%">

# Quantum Atom 2.0

**The world’s first full 118-element 3D atom simulator, with a nucleus explorer, light and entanglement labs, and a live tour from the electron cloud down to the Planck length.**

Free. In your browser. On your phone or your laptop. No install, no build step, no account.

[**Launch the live site**](https://nazat02.github.io/Quantum-Atom-2.0/) · [Atom Simulator](https://nazat02.github.io/Quantum-Atom-2.0/simulation.html) · [Nucleus Explorer](https://nazat02.github.io/Quantum-Atom-2.0/nucleus_explorer.html) · [Report a bug](https://github.com/nazat02/Quantum-Atom-2.0/issues)

`118 elements` · `52 molecules` · `2 themes: orange + blue` · `WebGL / Three.js r128` · `single-file pages`

</div>

---

Most atom diagrams show electrons circling a nucleus like planets. That picture (the Bohr model, 1913) is convenient but wrong about shape. In quantum mechanics an electron is a *cloud*: a 1s orbital is a sphere, a 2p orbital is a dumbbell, a 3d orbital branches into lobes. Quantum Atom draws those clouds directly, sampled from the real orbital mathematics and rendered as points of light in WebGL, so you can drag, rotate and zoom through the shapes a chemistry textbook only draws flat. ⚛️🌌

- **Live site:** <https://nazat02.github.io/Quantum-Atom-2.0/>
- **Repository:** <https://github.com/nazat02/Quantum-Atom-2.0>
- **Author:** Md. Shaikhul Hadis Nazat
- **Launch date:** 30 September 2026

## Two themes: Ember (orange) and Glass (blue)

Every page has a theme switch in the top bar. **Ember** is the original deep-black and orange look. **Glass** is a cool blue, iOS-style glass look and is the default for new visitors. Your choice is remembered per browser, and the favicon, WebGL tints and the 3D scenes follow it.

| Ember (orange) | Glass (blue) |
|:---:|:---:|
| <img src="images/sim-fe-real-orange.jpg" alt="Iron in Real Image Mode, Ember theme"> | <img src="images/sim-fe-real-blue.jpg" alt="Iron in Real Image Mode, Glass theme"> |

<img src="images/duo-both.jpg" alt="Ember and Glass themes side by side on laptops and phones" width="100%">

---

## Table of contents

1. [Gallery](#1-gallery)
2. [What is Quantum Atom?](#2-what-is-quantum-atom)
3. [Highlights](#3-highlights)
4. [The three pages](#4-the-three-pages)
5. [Quick start](#5-quick-start)
6. [Using the Atom Simulator](#6-using-the-atom-simulator)
7. [Using the Nucleus Explorer](#7-using-the-nucleus-explorer)
8. [Keyboard shortcuts](#8-keyboard-shortcuts)
9. [Shareable links and deep links](#9-shareable-links-and-deep-links)
10. [Moving between the two tools](#10-moving-between-the-two-tools)
11. [The science behind it](#11-the-science-behind-it)
12. [Performance, quality and mobile behaviour](#12-performance-quality-and-mobile-behaviour)
13. [Saved settings (localStorage)](#13-saved-settings-localstorage)
14. [Project structure](#14-project-structure)
15. [Architecture notes](#15-architecture-notes)
16. [Running locally and deploying](#16-running-locally-and-deploying)
17. [Browser support and requirements](#17-browser-support-and-requirements)
18. [Known limitations](#18-known-limitations)
19. [Troubleshooting](#19-troubleshooting)
20. [Accessibility](#20-accessibility)
21. [Contributing and feedback](#21-contributing-and-feedback)
22. [License and copyright](#22-license-and-copyright)
23. [Credits](#23-credits)
24. [SEO and discoverability](#24-seo-and-discoverability)
25. [Regenerating the gallery images](#25-regenerating-the-gallery-images)

---

## 1. Gallery

Every screenshot below is a real capture of the app (the device mockups frame those captures). Each exists in an orange (Ember) and a blue (Glass) version in [`images/`](images/).

### On every device

<table>
<tr>
<td width="50%"><img src="images/hero-orange.jpg" alt="Laptop and phone mockup, orange"></td>
<td width="50%"><img src="images/hero-blue.jpg" alt="Laptop and phone mockup, blue"></td>
</tr>
<tr>
<td><img src="images/family-orange.jpg" alt="Laptop, tablet and phone, orange"></td>
<td><img src="images/family-blue.jpg" alt="Laptop, tablet and phone, blue"></td>
</tr>
<tr>
<td><img src="images/phones-trio-orange.jpg" alt="Three phones, orange"></td>
<td><img src="images/phones-trio-blue.jpg" alt="Three phones, blue"></td>
</tr>
</table>

### Landing page

An interactive, scroll-driven introduction to the physics, with live WebGL scenes.

| Ember (orange) | Glass (blue) |
|:---:|:---:|
| <img src="images/landing-hero-orange.jpg" alt="Landing page hero, orange"> | <img src="images/landing-hero-blue.jpg" alt="Landing page hero, blue"> |

<img src="images/landing-laptop-orange.jpg" alt="Landing page on a laptop, orange" width="49%"> <img src="images/landing-laptop-blue.jpg" alt="Landing page on a laptop, blue" width="49%">

### Elements and render modes

All 118 elements, in five render styles plus Real Image Mode, Antimatter, Excited state, EM field and more.

| Mode | Ember (orange) | Glass (blue) |
|---|:---:|:---:|
| **Real Image** · iron | <img src="images/sim-fe-real-orange.jpg"> | <img src="images/sim-fe-real-blue.jpg"> |
| **Ultra** · gold | <img src="images/sim-au-ultra-orange.jpg"> | <img src="images/sim-au-ultra-blue.jpg"> |
| **Surface** · carbon | <img src="images/sim-c-surface-orange.jpg"> | <img src="images/sim-c-surface-blue.jpg"> |
| **Volumetric** · neon | <img src="images/sim-ne-volumetric-orange.jpg"> | <img src="images/sim-ne-volumetric-blue.jpg"> |
| **Hard** (glass shells) · argon | <img src="images/sim-ar-hard-orange.jpg"> | <img src="images/sim-ar-hard-blue.jpg"> |
| **Radioactive** · uranium | <img src="images/sim-u-radio-orange.jpg"> | <img src="images/sim-u-radio-blue.jpg"> |
| **Excited state** · hydrogen | <img src="images/sim-h-excited-orange.jpg"> | <img src="images/sim-h-excited-blue.jpg"> |
| **EM field** · iron | <img src="images/sim-fe-emfield-orange.jpg"> | <img src="images/sim-fe-emfield-blue.jpg"> |
| **Antimatter** · copper | <img src="images/sim-cu-antimatter-orange.jpg"> | <img src="images/sim-cu-antimatter-blue.jpg"> |

Clean, interface-free captures (hide the panels and just look at the atom):

| Element | Ember (orange) | Glass (blue) |
|---|:---:|:---:|
| **C** carbon | <img src="images/clean-c-orange.jpg"> | <img src="images/clean-c-blue.jpg"> |
| **Fe** iron | <img src="images/clean-fe-orange.jpg"> | <img src="images/clean-fe-blue.jpg"> |

<img src="images/phones-elements-orange.jpg" alt="Elements on phones, orange" width="49%"> <img src="images/phones-elements-blue.jpg" alt="Elements on phones, blue" width="49%">

### Nucleus Explorer

From the whole nucleus, to individual nucleons, to quarks, to the Planck-scale vacuum.

| View | Ember (orange) | Glass (blue) |
|---|:---:|:---:|
| **Iron nucleus** with interface | <img src="images/nuc-fe-ui-orange.jpg"> | <img src="images/nuc-fe-ui-blue.jpg"> |

<img src="images/nucleus-laptop-orange.jpg" alt="Nucleus Explorer on a laptop, orange" width="49%"> <img src="images/nucleus-laptop-blue.jpg" alt="Nucleus Explorer on a laptop, blue" width="49%">

---

## 2. What is Quantum Atom?

Most atom diagrams show electrons circling a nucleus like planets. That picture (the Bohr model, 1913) is convenient but wrong about shape. In quantum mechanics an electron is described by a wave function, and squaring it gives the probability of finding the electron at each point in space. The result is a *cloud*: a 1s orbital is a sphere, a 2p orbital is a dumbbell, a 3d orbital branches into lobes.

Quantum Atom renders those clouds directly. Each orbital is sampled from its real probability distribution and drawn as points of additive-blended light in WebGL, so you can drag, rotate and zoom through the actual shapes a chemistry textbook shows.

The project is a pair of linked browser tools plus a landing page that explains the physics:

| Tool | What it shows |
|---|---|
| **Atom Simulator** | Electron clouds for all 118 elements, with a data tab, many render modes, antimatter, an excited state, radioactive decay, an EM field view, and spacetime (4D), higher-dimension (N-D), Photon and Entangle labs |
| **Nucleus Explorer** | The nucleus as a live 3D cluster of protons and neutrons, zoomable to individual quarks and beyond, down to the Planck length |

The two tools share the same element selection, so you can move between them without losing your place.

---

## 3. Highlights

- **True orbital geometry.** Clouds are sampled from real orbital probability distributions, not artist-drawn shells.
- **All 118 elements**, hydrogen to oganesson, each with a data panel and electron configuration.
- **Searchable.** Find an element by name, symbol, atomic number or group.
- **Render modes:** Real Image, Smooth, Ultra, Surface, Hard (glass shells and heatmap surfaces), Volumetric and True mode, with nine Real Image colour types.
- **Two themes:** Ember (orange) and Glass (blue), switchable on every page.
- **Antimatter mode** that flips the scene to a mirror palette (and relabels particles as antiprotons and antineutrons in the Nucleus Explorer).
- **Excited state mode** showing an electron jumping between orbitals.
- **Radioactive mode** for unstable elements, with a decay panel (decay series, half-life, decay now or automatic).
- **EM field mode** that draws the electric and magnetic field, with density, glow and thickness controls.
- **Six lenses:** Atoms, **4D** spacetime (discrete snapshots or a continuous worldtube), **N-D** (3D up to 10D), **Photon** (thirteen scenes on what light is), **Entangle** (SPDC rings and Bell pairs with the CHSH test) and the **Nucleus Explorer**.
- **Zoom into the core.** Scroll in past the electrons and the same live nucleus as in the Nucleus Explorer appears inside the simulator, quarks and gluons included.
- **Dive to Planck.** One click flies you down to the Planck length (1.6 × 10⁻³⁵ m), where virtual particle pairs flicker and spacetime foam churns, with a live scale ruler.
- **Shareable links** to any element, for example `simulation.html#el=Fe`.
- **Runs on a phone.** Panels become a bottom sheet on small screens.
- **Smart quality.** The app probes your device, picks a quality level, and steps it up or down as the frame rate allows. You can also pick Eco, Low, Medium, High or Ultra yourself.
- **Self-contained pages.** Each page is a single HTML file with its own CSS and JavaScript.

---

## 4. The three pages

### `index.html`: landing page

An interactive, scroll-driven introduction to the physics and history behind the simulator. It runs its own live WebGL scenes (hero cloud, Bohr-versus-quantum comparison, model cards). Sections, in order:

| Section | Content |
|---|---|
| **Hero** | A live orbital cloud with an orbital picker (1s, 2s, 2p, 3d) and launch buttons |
| **Stats strip** | 2,400+ years of atomic science, 118 elements, 52 molecules, 2.6M max points per orbital, 60 fps target, version 2.0 |
| **Orbital shapes** | Why electrons are clouds and not dots |
| **Bohr vs Quantum** | Two live 3D panels side by side (sodium, 2 · 8 · 1) |
| **How to read an orbital** | *n*, *l*, *m*ₗ, *m*ₛ, and the Aufbau, Pauli and Hund rules |
| **History** | A scroll-driven timeline from Democritus to the probability cloud |
| **Models** | Seven pictures of the atom with what each got right, where it broke, and key numbers |
| **How small is small** | Eight orders of magnitude, from atom to quark |
| **The people behind the atom** | Eighteen scientists, filterable by theme, with attributed quotes |
| **Elements** | A clickable periodic table with block filters, and an **Open in Simulator** button that follows the selected element |
| **Project contents** | Cards describing the two tools |
| **Features** | The six lenses, Photon mode’s thirteen scenes, and an explanation of entanglement |
| **Changelog** | What is new in 2.0 |
| **FAQ** | Short answers to common questions |
| **Contribute** | Why the project exists, plus ways to help (GitHub star and share, optional donation) |
| **Call to action** | Buttons to both tools |

### `simulation.html`: Atom Simulator

The main tool. A full-screen WebGL canvas with an element browser and data tab on the left, a **Tools** panel of modes on the right, and a HUD showing the current element and zoom scale. See [section 6](#6-using-the-atom-simulator).

### `nucleus_explorer.html`: Nucleus Explorer

A full-screen 3D view of the selected element’s nucleus as a cluster of protons and neutrons, zoomable down to quarks and the Planck-scale vacuum. See [section 7](#7-using-the-nucleus-explorer).

---

## 5. Quick start

**Just use it:** open the live site at <https://nazat02.github.io/Quantum-Atom-2.0/>.

**Run it yourself:**

```bash
git clone https://github.com/nazat02/Quantum-Atom-2.0.git
cd Quantum-Atom-2.0

# any static file server works; for example:
python3 -m http.server 8000
```

Then open <http://localhost:8000/index.html>.

You can also open `index.html` directly from disk (`file://`) and it will work, because there are no cross-file fetches. You do need an internet connection either way, since Three.js and the fonts load from a CDN (see [section 17](#17-browser-support-and-requirements)).

The first time you open a tool page you will be shown the project licence (see [section 22](#22-license-and-copyright)). Accept it to continue.

---

## 6. Using the Atom Simulator

### Layout

- **Canvas (centre).** Drag to rotate, scroll or pinch to zoom.
- **Left panel.** Two tabs:
  - **EXPLORE:** lens chips, a search box, and the element grid.
  - **DATA:** facts for the selected element, related-element chips, and, in 4D and N-D modes, spacetime settings.
- **Tools panel (right).** Toggle switches for render and physics modes, plus *Scale*, *View* and *Cloud & Zoom* groups.
- **HUD.** The element symbol and name, plus a zoom-scale readout.
- **Scale HUD.** Appears as you zoom into the core, with a ladder of length scales.
- **Top bar.** Theme switch, **HOME**, **NUCLEUS EXPLORER**, **CLASSIC EDITION** and **LICENSE**.

### Lens chips (EXPLORE tab)

| Chip | What it does |
|---|---|
| **ATOMS** | Browse and render individual elements (the default) |
| **4D** | Draw the atom in spacetime (x, y, z plus time). Choose **DISCRETE** snapshots or one **CONTINUOUS** worldtube |
| **N-D** | Extend the atom from 3D up to 10D with a dimension slider. Each extra dimension beyond time becomes a labelled axis. An exploratory visualisation, not a claim about the physical universe |
| **PHOTON** | Thirteen scenes about what light is: yin-yang cloud, linear and circular waves, wave packets, real photon, OAM vortex, atom emission, atomic photon, Gaussian and sech² pulses, pulse in glass, and more. Wavelength, helicity, brightness, density and time speed are adjustable, with live numbers for energy and momentum |
| **ENTANGLE** | **SPDC rings** (type-II down-conversion) and **Bell pair** with adjustable polariser angles and the CHSH test worked out live |
| **MOLECULES** | Hidden in the shipped build, see [Known limitations](#18-known-limitations) |

### Tools panel toggles

| Group | Toggle | Effect |
|---|---|---|
| Render style | **Real image mode** | Photographic-style glow, with a choice of colour type (below) |
| | **Smooth orbitals** | Soft blended cloud |
| | **Ultra mode** | Mesh-based, high fidelity |
| | **Surface mode** | Draw orbital surfaces |
| | **Hard mode** | Smooth heatmap surfaces, with Solid, Cutaway, Half and Glass looks, per-shell layer toggles and colour themes (Prism, Aurora, Sunset, Ocean, Candy, Neon, Galaxy) |
| | **Volumetric mode** | Volume-style render |
| | **True mode** | True orbital shapes in any style |
| Scene | **Antimatter** | Anti-particle palette |
| | **Radioactive mode** | α · β · γ · fission. Available for radioactive elements only; opens a decay panel with **Decay now**, **Auto** and **Exact** controls and the element’s decay series and half-life |
| | **Excited state** | Electron jumps between orbitals |
| | **EM field** | Electric and magnetic field, with density, glow and thickness controls |
| | **Cartesian grid** | x, y, z reference grid |
| 4D time *(4D and N-D)* | **Time flowing** | Pause or resume time |
| | **Motion blur** | Continuous mode, quarks to vacuum |
| | **Time speed** | Tap to cycle the speed, reverse available |
| Scale | **Dive to Planck** | Fly to 1.6 × 10⁻³⁵ m in one click |
| | **3D vacuum** | Switch the Planck-scale vacuum between a flat 2D view and a 3D fly-through you can drag to look around |
| View | **Reset view** | Re-centre the model |

### Cloud & Zoom controls

| Control | Details |
|---|---|
| **Quality** | **Auto** (tuned for your device) or a fixed level: Eco, Low, Medium, High, Ultra |
| **Cloud density** | Main slider plus − / + buttons. Log scale, up to 1000×. Lower it for slow devices, raise it for detail |
| **Jitter** | A “living shimmer”: points wobble while the orbital shape holds |
| **Real image colour** | **EMBER, BRAND, PAGE THEME, WARM, RED, CLASSIC, RADIAL, ANGULAR, SHELL** |
| **Page theme parameters** | Manual colour parameters with a **RESET** |
| **Zoom** | Slider plus − / + buttons, with **FIT** and **RESET** |

The panel collapses with its header toggle, and starts collapsed on phones.

### Real Image colour types

- **Ember, Brand, Page theme:** palette-based colouring
- **Warm, Red, Classic:** fixed colour schemes
- **Radial:** colour varies with distance from the nucleus
- **Angular:** colour varies with direction
- **Shell:** colour varies by electron shell

### Data tab

Shows facts for the selected element (atomic mass, category, period and so on), plus:

- **Neighbours:** the elements immediately before and after.
- **Similar:** up to six elements from the same category, nearest first. Click any chip to jump to that element.
- **Spacetime** (in 4D and N-D): the time model in use and how much history is shown.

### Search

The search box matches name, symbol, group and atomic number. Press `/` anywhere to focus it. The result list filters as you type, with a “no match” note when nothing fits.

---

## 7. Using the Nucleus Explorer

The Nucleus Explorer builds the selected element’s nucleus as a real 3D cluster and lets you zoom through scales.

### What you can do

- **Pick any element.** Its actual proton and neutron counts are built into the cluster.
- **Scroll to zoom** from the whole nucleus, down to individual nucleons, then to **up and down quarks**.
- **Keep scrolling in**, past the quarks and through roughly eighteen more orders of magnitude to the **Planck length**, where virtual particle pairs flicker and spacetime foam churns.
- **Tap a nucleon to focus on it** and read its structure in a side panel. Press `Esc` to clear the focus.
- **Read the live scale ruler**, which shows exactly how small your current view is.
- **Dive to Planck** flies you all the way down in one click.
- **Switch the vacuum** between a flat 2D view and a 3D fly-through.

### Toolbar

| Button | Effect |
|---|---|
| **ANTIMATTER** | Mirror palette; protons and neutrons are relabelled antiprotons and antineutrons |
| **HOLO MODE** | Holographic-style rendering |
| **VOLUMETRIC MODE** | Volumetric rendering |
| **DIVE TO PLANCK** | Fly to the Planck length |
| **3D VACUUM** | Toggle the 2D or 3D Planck-scale vacuum |

The **Cloud & Zoom** group (density, jitter, nuclear motion and zoom) works the same way as in the Atom Simulator.

### Tabs

- **EXPLORE:** search and element list.
- **DATA:** details for the selected element’s nucleus.

---

## 8. Keyboard shortcuts

Shortcuts are ignored while you are typing in a text field, and they never override browser shortcuts (Ctrl, Cmd or Alt combinations).

### Atom Simulator

| Key | Action |
|---|---|
| `←` / `→` | Previous / next element |
| `/` | Focus the search box (opens the panel if collapsed) |
| `R` | Jump to a random element |
| `Esc` | Close the Cloud & Zoom panel |
| Drag | Rotate |
| Scroll / pinch | Zoom |

### Nucleus Explorer

| Key | Action |
|---|---|
| `←` / `→` | Previous / next element |
| `/` | Focus the search box |
| `+` or `=` | Zoom in |
| `−` or `_` | Zoom out |
| `0` | Fit the whole nucleus |
| `Esc` | Clear the focused nucleon (or clear the search when typing) |

---

## 9. Shareable links and deep links

Both tools read and write the URL hash, so the address bar always describes what you are looking at.

| URL | Result |
|---|---|
| `simulation.html#el=Fe` | Simulator opens on iron |
| `simulation.html#el=26` | Same, using the atomic number |
| `nucleus_explorer.html#el=Fe` | Nucleus Explorer opens on iron |
| `nucleus_explorer.html#el=Au` | Nucleus Explorer opens on gold |

Symbols are case-insensitive. Deep links take priority over any saved state. Changing the hash while the page is open (for example by editing the address) updates the view without a reload.

The document title also updates as you browse, for example *Iron (Fe) — Quantum Atom 2.0*.

> In sandboxed previews that block URL changes, the address bar update is skipped silently; everything else still works.

---

## 10. Moving between the two tools

The pages are designed to be used together:

- The simulator’s **NUCLEUS EXPLORER** nav button always points at the *currently selected element*, so you arrive on the same nucleus.
- The Nucleus Explorer’s **ATOM EXPLORER** nav button does the reverse.
- On the landing page, the periodic table’s **OPEN IN SIMULATOR** button follows whichever element you select.
- **Zooming in far enough** in the simulator reveals the same live nucleus that the Nucleus Explorer shows, so you can go from electron cloud to quarks without leaving the page.
- Short query flags (`?from=nucleus`, `?from=atom`) tell the receiving page that you arrived by hand-off, so it can open with the right intro animation and a hint toast.
- The brand logo and **HOME** link on both tools return to the landing page.

Link map:

```
                 ┌────────────────┐
                 │   index.html   │  landing page
                 └───┬────────┬───┘
        Launch       │        │      Open Nucleus Explorer
                     ▼        ▼
        ┌────────────────┐  ┌──────────────────────┐
        │ simulation.html│◄►│ nucleus_explorer.html│
        └────────────────┘  └──────────────────────┘
          (same element carried across via #el=SYMBOL)
```

---

## 11. The science behind it

### Orbital clouds

Each orbital is a solution of the Schrödinger equation for the hydrogen-like atom, labelled by four quantum numbers:

| Number | Name | Range | Meaning |
|---|---|---|---|
| *n* | Principal | 1, 2, 3… | Size and energy |
| *l* | Angular | 0 to *n* − 1 | Shape (0 = s, 1 = p, 2 = d, 3 = f) |
| *m*ₗ | Magnetic | −*l* to +*l* | Orientation (2*l* + 1 choices) |
| *m*ₛ | Spin | ±½ | Spin direction |

The renderer samples points from the orbital probability distribution, so the cloud is denser where the electron is more likely to be found. A single pure geometry function for subshell radius and shape feeds both the point-cloud renderer (the default) and the Ultra-mode mesh renderer, which keeps every mode visually consistent by construction.

### Electron configurations

Configurations are **ground-state** configurations built with the **Madelung (Aufbau) filling order**, with the known exceptions applied, including chromium, copper, palladium, gold and several lanthanides and actinides. For the heaviest elements the configurations are **predictions**, since those atoms exist for only fractions of a second.

The filling rules used:

- **Aufbau:** lowest-energy orbitals fill first (1s, 2s, 2p, 3s, 3p, 4s, 3d and on).
- **Pauli exclusion:** at most two electrons per orbital, so shell *n* holds 2*n*² electrons (2, 8, 18, 32).
- **Hund’s rule:** within a subshell, electrons occupy separate orbitals with parallel spins before pairing.

### Element data

Each of the 118 elements carries: atomic number (Z), symbol, name, atomic mass, mass number of the most abundant isotope, and category. Period is derived from atomic number (with palladium correctly kept in period 5), and s/p/d/f blocks come from the configuration.

### Light and entanglement

Photon mode treats a photon as a packet of the electromagnetic field whose arrival at a detector follows probability, not as a tiny bullet. Entangle mode shows a pump photon splitting in a crystal into two polarisation-entangled photons (the interlocking rings seen in long-exposure photographs), alongside the polarisation correlations and the CHSH test.

### Scale

The scale HUD and ruler express length in metres. Reference points used on the landing page:

| Scale | Object |
|---|---|
| 10⁻¹⁰ m | The atom |
| 10⁻¹⁴ m | The nucleus |
| 10⁻¹⁵ m | Proton and neutron (about 1.7 fm) |
| < 10⁻¹⁸ m | Quarks and electrons (no measured size) |
| 1.6 × 10⁻³⁵ m | Planck length |

### Honest disclaimer

No picture of an atom is literal: atoms are far smaller than the wavelength of visible light. The clouds are computed from the orbital mathematics and drawn as points of light so you can *see* their form. The nucleon, quark and Planck-scale views, the N-D mode, and the artistic Hard and True render styles are illustrative visualisations, not measurements.

---

## 12. Performance, quality and mobile behaviour

- **Target:** 60 fps on a typical laptop.
- **Smart quality.** On load the simulator probes the GPU string, core count, memory, texture limits and whether the device is mobile. It picks a starting level and a hard cap, then measures the real frame rate: it climbs a level after two smooth windows and drops one if it lags. The last stable level is remembered per device. Picking a level yourself, or touching the density slider, stops auto-tuning until you press **AUTO** again.
- **Quality levels:** Eco, Low, Medium, High, Ultra. Each one sets cloud density, point budget and the render-resolution cap, along with the Real Image look (dot size, opacity, softness, gain).
- **Cloud density** is the main manual dial. It can be raised to 1000× on a strong GPU, or lowered on a slow one.
- **Touch and small screens** (width up to 900 px, or a coarse pointer):
  - the left panel becomes a bottom sheet,
  - the Cloud & Zoom group starts collapsed,
  - point memory is halved and the default quality is lower.
- **Software rendering.** If the browser reports a software WebGL renderer (SwiftShader, llvmpipe), the simulator starts at Eco and stays there in Auto mode. Choose a higher level manually if you want more detail and can wait for frames.
- **Pixel ratio** is capped by the quality level (at most 2) to avoid needless fill-rate cost on high-DPI screens.
- **Delta-time is clamped** so a background tab returning to focus does not cause a huge animation jump.

Tips if it feels slow: pick a lower quality level, lower Cloud density, turn off Ultra, Surface, Hard and Volumetric modes, turn off Real Image Mode, and close other GPU-heavy tabs.

---

## 13. Saved settings (localStorage)

The simulator remembers your setup between visits. Nothing leaves your browser.

| Key | Contents |
|---|---|
| `qa2` | JSON object: last element (`Z`), last molecule index (`mol`), `mode`, active toolbar `toggles`, cloud `density`, and the remembered `quality` level for this device |
| `qa2.vac3d` | `"1"` if the 3D vacuum was on. Shared by the simulator and the Nucleus Explorer |
| `qa-theme` | `"glass"` (blue) or `"ember"` (orange). Shared by all three pages |
| `qa.licence.accepted` | The accepted licence version stamp |

Deep links (`#el=…`) always win over saved state. If storage is blocked (private browsing, sandboxed embed), the app carries on without saving.

To reset everything, clear this site’s data in your browser, or run in the console:

```js
['qa2','qa2.vac3d','qa-theme'].forEach(k => localStorage.removeItem(k));
```

---

## 14. Project structure

```
Quantum-Atom-2.0/
├── index.html            Landing page: physics, history, element table, features, FAQ
├── simulation.html       Atom Simulator (single file)
├── nucleus_explorer.html Nucleus Explorer (single file)
├── elements.html         Periodic-table hub linking all 118 element pages (generated)
├── element/              118 crawlable element pages, e.g. element/iron.html (generated)
├── 404.html              Not-found page (generated)
├── sitemap.xml           All indexable URLs (generated)
├── robots.txt            Crawl rules + sitemap pointer (generated)
├── manifest.webmanifest  Web app manifest (generated)
├── og-image.png          1200x630 social share image (generated)
├── favicon.ico, apple-touch-icon.png, icon-*.png   Icons (generated)
├── tools/build_seo.py    SEO generator (see section 24)
├── tools/seo_audit.py    SEO checker (see section 24)
├── images/               All README screenshots and device mockups (orange + blue)
├── preview.png           Preview image (README)
├── README.md             This file
└── LICENSE               Licence terms (see section 22)
```

Approximate sizes: `index.html` ≈ 200 KB, `nucleus_explorer.html` ≈ 205 KB, `simulation.html` ≈ 1 MB. Each contains its own HTML, CSS and JavaScript.

The older **Classic Edition** is hosted separately at <https://nazat02.github.io/Quantum-Atom/index_dark.html> and is linked from the site.

---

## 15. Architecture notes

**Single-file pages.** Each page is a self-contained HTML document. There is no bundler, no package manager and no module graph, so the project deploys anywhere that can serve static files.

**Rendering stack.** WebGL through **Three.js r128**, loaded from cdnjs. Orbitals are point clouds drawn with layered additive sprites (hollow boundary-shell sampling), which gives the soft glow instead of hard-edged solid geometry. Ultra, Surface, Hard and Volumetric modes reuse the same geometry description.

**Themes.** The theme lives on `<html data-theme="glass|ember">`. A tiny inline script (`qa-theme-init`) applies the saved theme before first paint so the page never flashes the wrong one. Glass is the default. Ember is the original look, left untouched underneath the Glass overrides. Switching fires a `qa-themechange` event that the favicon and WebGL tints listen to.

**Simulator engine layout** (in `simulation.html`, in order):

1. Console safety shim, so a partial or replaced `console` in embedded runtimes can never break the app.
2. Palette and element table (`RAW_ELEMENTS` → derived `ELEMENTS`).
3. Orbital geometry and point-cloud sampling.
4. Render modes (Smooth, Ultra, Surface, Hard, Volumetric, True, Real Image).
5. Excited-state, radioactive, EM-field, 4D and N-D models.
6. Photon and Entangle labs.
7. UI: panels, toolbar, Cloud & Zoom controls, keyboard navigation.
8. **Bootstrap** (`setMode('atom'); selectElement(1);`).
9. **Smart layer:** search intelligence, remembered state, deep links, smart quality, related-element chips, and the hand-off to the nucleus view.

**Shared view code.** The simulator and Nucleus Explorer share the same deep-zoom “vacuum” view (2D and 3D modes), the same scale HUD approach, and the same control vocabulary (density, jitter, zoom), which is why the nucleus you reach by zooming in the simulator matches the Nucleus Explorer.

**State and URLs.** Selection lives in a small state object. A wrapper around `selectElement` keeps the tile in view, updates `document.title`, writes the URL hash with `history.replaceState`, saves to `localStorage`, and refreshes the Nucleus Explorer link.

**Touch and UI rules.** Each page carries a `qa-ux-gesture` script (identical in all three) and a `qa-ux-css` block.

- A finger that is scrolling never activates anything: slider values, clicks and steppers apply only on a clean tap or a deliberate sideways drag.
- New press-and-hold buttons use `QAGesture.bindStep`; never act on `pointerdown` for touch.
- On the landing page, vertical swipes over 3D scenes scroll the page, and wheel zoom on the hero needs Ctrl or Cmd.
- On landscape phones, the tool-page sheets become a right-hand drawer.

**Robustness details.**

- All `localStorage` and `history.replaceState` calls are wrapped in `try/catch` for sandboxed and private contexts.
- Keyboard handlers skip text inputs and modifier combinations.
- Canvas sizing, pixel ratio and animation delta are all clamped.
- Panels, toggles and inputs carry `aria-*` labels and states.

---

## 16. Running locally and deploying

### Local

Any static server works:

```bash
python3 -m http.server 8000        # Python
npx serve .                        # Node
php -S localhost:8000              # PHP
```

Opening the files straight from disk also works.

### GitHub Pages

1. Push the files to a repository.
2. In **Settings → Pages**, choose the branch and root folder.
3. The site appears at `https://<user>.github.io/<repo>/`.

Keep the three HTML files in the same folder, because the links between them are relative (`simulation.html`, `nucleus_explorer.html`, `index.html`).

### Other hosts

Netlify, Cloudflare Pages, Vercel (as a static site), S3 plus CloudFront, or any web server. No server-side code is needed.

### Offline use

The pages fetch Three.js r128 and two Google Fonts from CDNs. To run fully offline, download `three.min.js` r128 and the fonts, host them alongside the pages, and update the `<script>` and `<link>` tags. If you do this, check the licence terms in [section 22](#22-license-and-copyright) first.

---

## 17. Browser support and requirements

| Requirement | Detail |
|---|---|
| Browser | A current version of Chrome, Edge, Firefox or Safari (desktop or mobile) |
| Graphics | WebGL enabled |
| JavaScript | Required |
| Network | Needed on first load for Three.js (cdnjs) and Google Fonts (Rajdhani, Share Tech Mono) |
| Screen | Phone through desktop; layout adapts |

Fonts fall back to system fonts if Google Fonts cannot be reached.

---

## 18. Known limitations

- **Molecules.** The landing page describes 52 molecules, but the simulator’s Molecules mode is currently switched off (`MOLECULES_ENABLED = false` in `simulation.html`, and its chip is hidden). The code and `#mol=` deep-link handling remain. To bring it back, set the flag to `true` **and** remove the `hidden` / `style="display:none"` attributes from the `#mode-molecules` chip. Until then, either re-enable it or adjust the landing-page copy so the two agree.
- **Missing generated files.** `elements.html` is referenced by the sitemap and the element pages but is produced by `tools/build_seo.py`; run the generator (section 24) if it is absent from your checkout.
- **CDN dependency.** Without access to cdnjs the 3D scenes will not load.
- **Not a measurement.** Nucleon, quark and Planck-scale views are illustrative. Quark and gluon depictions are simplified, and nothing in the Planck-scale view is an observed structure. N-D mode is an exploratory visualisation.
- **Superheavy elements.** Configurations for the heaviest elements are predictions.
- **Single-electron sampling model.** Clouds show hydrogen-like orbital shapes per subshell; they do not model electron-electron correlation.
- **Very high density settings** can overwhelm integrated GPUs. Smart quality helps but is not a guarantee.
- **Sandboxed previews** may block address-bar updates and storage, so shareable links and remembered settings can be unavailable there.

---

## 19. Troubleshooting

| Symptom | Likely cause and fix |
|---|---|
| Blank canvas or a page stuck on “Loading Quantum Atom 2.0…” | Three.js did not load. Check your connection, or whether a blocker is stopping `cdnjs.cloudflare.com` |
| “WebGL not supported” or black scene | Enable hardware acceleration in your browser, or update your GPU drivers |
| The page is covered by a licence dialog | Read and press **Accept & continue**. Declining leaves the tool locked |
| Cloud looks sparse and chunky | Auto quality may have chosen Eco (common on software rendering). Pick a higher level under Cloud & Zoom → Quality |
| Choppy animation | Pick a lower quality level or lower **Cloud density**; turn off Ultra, Surface, Hard, Volumetric and Real Image modes |
| Wrong colours after switching theme | Reload once; the theme is applied before first paint from `qa-theme` |
| Shortcuts do nothing | Click the canvas first, or make sure focus is not inside a text field |
| Link to an element opens the wrong one | Use the symbol (`Fe`) or atomic number (`26`) after `#el=` with no spaces |
| Settings not remembered | Storage is blocked (private mode or embed). This is harmless |
| Simulator opens on an old element | It restores your last session; pass `#el=H` to override |
| Layout looks cramped on a phone | Collapse the left panel with the ‹ toggle and the Tools panel with its header |

---

## 20. Accessibility

- Interactive controls use real `<button>` and `<a>` elements with `aria-label`, `aria-expanded` and `aria-controls` where relevant.
- Live regions announce status changes (for example the empty-search note and the nucleon focus panel).
- Visible `:focus-visible` outlines are provided.
- Animations respect **`prefers-reduced-motion`**.
- Full keyboard navigation for stepping through elements, searching and zooming (see [section 8](#8-keyboard-shortcuts)).
- Safe-area insets are respected on notched phones.

Known gap: the core experience is a WebGL canvas, which is inherently visual. Text data for each element is available in the Data tab as an alternative.

---

## 21. Contributing and feedback

The source is available to read and learn from under the terms in the [licence](#22-license-and-copyright). Bug reports and suggestions are welcome through the repository’s issue tracker: <https://github.com/nazat02/Quantum-Atom-2.0/issues>.

When reporting a problem, please include:

1. Which page (`index`, `simulation` or `nucleus_explorer`).
2. Browser and version, and device (phone or desktop).
3. The steps to reproduce, including the element, theme and any toggles that were on.
4. The quality level shown under Cloud & Zoom, and whether cloud density was changed.
5. Any error text from the browser console (`F12` → Console).

Before proposing code changes, please open an issue first to agree on scope. Keep in mind the project’s design constraints:

- No build step and no runtime dependencies beyond Three.js r128.
- Each page remains a single self-contained HTML file.
- The simulator and the Nucleus Explorer keep the same control vocabulary.
- Both themes (Ember and Glass) must keep working.
- Anything shipped should be reflected on the landing page and in this README.

---

## 22. License and copyright

Copyright © 2026 **Md. Shaikhul Hadis Nazat**. All rights reserved.

The source files carry this notice: *source-available, non-commercial licence: see `LICENSE`. Copying, re-hosting, or commercial use without written permission is prohibited.*

In plain terms, you are free to view the source and use the official site. Re-hosting, redistributing or commercial use requires written permission from the author. The `LICENSE` file in the repository is the authoritative text; if this summary and `LICENSE` ever differ, `LICENSE` wins. The screenshots and mockups in `images/` are captures of the app and fall under the same licence.

Official site: <https://nazat02.github.io/Quantum-Atom-2.0/>

Third-party components keep their own licences: **Three.js** (MIT) and the **Rajdhani** and **Share Tech Mono** fonts (SIL Open Font License), served from their CDNs.

---

## 23. Credits

- **Design, physics and engineering:** Md. Shaikhul Hadis Nazat
- **3D engine:** [Three.js](https://threejs.org/) r128
- **Typefaces:** Rajdhani and Share Tech Mono, via Google Fonts
- **Science:** the orbital shapes, filling rules and scale figures follow standard quantum-mechanics and chemistry references. The scientists’ quotes on the landing page are marked where they are only “widely attributed” and their exact source is uncertain.

*Every model was right, until it wasn’t. This one at least shows you the cloud.*

---

## 24. SEO and discoverability

The three application pages are canvas apps, so search engines see little text in them. The SEO layer adds that text and the metadata around it without changing how the apps behave.

**What is in place**

- Unique `<title>` and meta description, canonical URL, robots directives, Open Graph and Twitter cards on every page.
- JSON-LD structured data: `WebSite`, `WebApplication`, `Person`, `WebPage`, `BreadcrumbList`, and `FAQPage` (built from the visible FAQ so the two cannot disagree).
- 118 static element pages (`element/<name>.html`) plus the `elements.html` hub. These carry the electron configuration, particle counts, a short FAQ and a deep link into the simulator (`simulation.html#el=Fe`). They are generated from the same element table the simulator uses, so the numbers always match.
- A single `<h1>` and a crawlable text description on the simulator and Nucleus Explorer, with a `<noscript>` fallback.
- `sitemap.xml`, `robots.txt`, `404.html`, web manifest, icons and a 1200x630 share image.

**Regenerating.** The generator is a development tool only; the site itself still has no build step and nothing to install.

```
python3 tools/build_seo.py     # rebuild pages, sitemap and the injected head blocks (idempotent)
python3 tools/seo_audit.py     # verify titles, canonicals, JSON-LD, links and the sitemap
```

Set `QA_BASE_URL` (for example `https://example.com/`) before running the build when the site moves to a custom domain, and `QA_LASTMOD` to override the date written to the sitemap. Image generation needs Pillow; without it the existing images are kept.

**After deploying**

1. Add the site as a property in Google Search Console and Bing Webmaster Tools and submit `sitemap.xml`.
2. Note that crawlers only read `robots.txt` at the root of a host. On a GitHub project page (`username.github.io/Quantum-Atom-2.0/`) that root belongs to the user site, so this repository’s `robots.txt` takes effect only on a custom domain. The sitemap submission above works either way.
3. Re-run the generator whenever you add or rename a page or change the element table.

---

## 25. Regenerating the gallery images

The images in `images/` were captured from the running app with a headless browser (Playwright), once per theme, and composed into device mockups (CSS laptop, tablet and phone frames) at 3200 × 2000 px.

- Screens: 1920 × 1200 for desktop, 390 × 844 for phone and 1024 × 768 for tablet, with the theme set by writing `qa-theme` (`glass` or `ember`) to `localStorage` before load.
- The licence dialog is accepted once per capture.
- Headless machines without a GPU report a software WebGL renderer, which makes Smart quality pick Eco. Select a higher level under Cloud & Zoom → Quality before capturing, or the clouds will look thin.

Full-resolution PNG versions of the mockups are kept outside the repository because of their size.
