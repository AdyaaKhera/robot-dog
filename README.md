<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2B0519,50:A8105F,100:F5C400&height=220&section=header&text=Robot%20Dog&fontSize=72&fontColor=ffffff&fontAlignY=38&desc=A%20LEGO%20Technic%20Quadruped%20on%20a%20Raspberry%20Pi%20Pico&descAlignY=60&descSize=17&animation=fadeIn" width="100%" alt="Robot Dog banner"/>

<a href="https://github.com/AdyaaKhera/robot-dog">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1000&color=D4187A&center=true&vCenter=true&width=640&lines=Four+legs%2C+one+servo+each;MicroPython+on+a+Raspberry+Pi+Pico;Animated+eyes+on+an+OLED+screen;Saved+starting+position+for+every+leg;Every+failure+filmed+and+fixed" alt="Project capabilities" />
</a>

<br/>

![Board](https://img.shields.io/badge/Board-Raspberry_Pi_Pico-A8105F?style=for-the-badge&logo=raspberrypi&logoColor=white)
![Language](https://img.shields.io/badge/Language-MicroPython-2B0519?style=for-the-badge&logo=micropython&logoColor=white)
![Actuation](https://img.shields.io/badge/Actuation-4_Micro_Servos-A8105F?style=for-the-badge)
![Display](https://img.shields.io/badge/Display-128x64_OLED-2B0519?style=for-the-badge)
![Frame](https://img.shields.io/badge/Frame-LEGO_Technic-F5C400?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-In_Progress-D4187A?style=for-the-badge)

**[Overview](#overview)** · **[Demonstration](#demonstration)** · **[What Went Wrong](#what-went-wrong-and-how-i-fixed-it)** · **[Walking Gait](#walking-gait)** · **[Wiring](#wiring)** · **[Setup](#installation-and-setup)** · **[Known Limitations](#known-limitations)** · **[Contributing](#contributing)**

</div>

---

## Overview

> A small four-legged robot built from LEGO Technic, four micro servos and a Raspberry Pi Pico, with an OLED screen for a face. Each leg has a single servo, so it can swing its legs but can't lift its feet. Getting it to walk took a day of falling over, slipping and going the wrong way, and this README shows each of those failures and what fixed it.

**This project is in progress.** I'll keep adding new versions and more capabilities. If you find a fault, please [open a pull request](#contributing).

<table>
<tr>
<td align="center" width="25%"><b>Walking</b><br/><sub>Legs step forward one at a time, then all four push back together</sub></td>
<td align="center" width="25%"><b>Leg Tuning</b><br/><sub>Nudge each leg a few degrees and save its starting position</sub></td>
<td align="center" width="25%"><b>Animated Eyes</b><br/><sub>Normal, blink, happy, love, angry, sad, surprised and sleepy</sub></td>
<td align="center" width="25%"><b>Steering</b><br/><sub>Separate step size for the left and right legs</sub></td>
</tr>
</table>

---

## Demonstration

<div align="center">

<img src="media/08-walking.webp" width="720" alt="The robot dog walking toward the camera"/>

*The final walk, at 2x speed. All four legs take equal steps, and it goes toward its face.*

</div>

---

## What Went Wrong and How I Fixed It

These are the clips I filmed along the way, in order. They all play at normal speed.

| # | What I saw | Cause | Fix |
|:--:|:--|:--|:--|
| 1 | Legs didn't swing together | Smooth LEGO holes slipping on the servo shafts | Not caught yet |
| 2 | Sat down on the table | Slipping legs, and a test that moves all four at once | Refitted the legs, which didn't last |
| 3 | Tipped over | Legs still slipping | Stopped changing code, fixed the legs |
| 4 | Legs held | | Servo arms and rubber bands |
| 5 | Crept and turned | Plastic feet sliding on wood | Changed one thing at a time |
| 6 | Legs dropped out and pointed the wrong way | Weak batteries, and flipped signs in the code | New batteries, then corrected signs |
| 7 | Nearly straight, but uneven | A steering setting hiding the real faults | Equal, smaller steps |

### 1. The legs moved in the air, but not together

<img src="media/01-air-test.webp" width="480" alt="The dog held in the air: the front leg swings while the back leg stays still"/>

- **What's wrong:** All four servos were told to do the same sweep. The front leg swings, and the back leg next to it hardly moves.
- **Why:** The legs were LEGO beams screwed straight onto the servos. A servo shaft has teeth, but a LEGO hole is smooth, so the shaft could turn without taking the leg with it. I didn't catch this yet, because in the air it looked close enough.

### 2. On the table, it sat down

<img src="media/02-sits-down.webp" width="480" alt="The dog tips back and its legs splay out"/>

- **What's wrong:** As soon as the legs carry weight, they end up at different angles and the body drops back.
- **Why:** This test swings all four feet the same way at once, which moves the body off its feet. The loose legs made it worse, because each one stopped somewhere different.
- **What I tried:** I centered all the servos and refitted the legs pointing straight down.

### 3. It tipped over

<img src="media/03-tips-over.webp" width="480" alt="The dog takes a few steps, then falls onto its front corner"/>

- **What's wrong:** It takes a few steps, then a leg gives way and it falls onto a front corner.
- **Why:** Centering the servos couldn't help, because the servos weren't what was moving. The legs were still turning on the shafts, and tightening the screws didn't stop them.
- **Fix:** I stopped changing the code and fixed the legs.

### 4. The fix: servo arms and rubber bands

<img src="media/04-rubber-bands.webp" width="480" alt="Close-up of the legs, held to the servo arms with rubber bands"/>

- **What changed:** Each leg is now strapped with rubber bands to the plastic arm that comes with the servo. The arm has teeth that lock onto the shaft, so the leg has to turn with it.
- **Also added:** A `tune()` mode that nudges each leg a few degrees and saves its starting position, since the teeth only let you fit a leg at certain angles.

### 5. It stayed up, but crept and turned

<img src="media/05-creeps-and-turns.webp" width="480" alt="The dog shuffles forward slowly and turns to one side"/>

- **What's wrong:** It finally stays standing, but it barely gets anywhere and drifts to its own right.
- **Why:** The feet are bare plastic on smooth wood, so they slide back almost as much as they push.
- **What I tried:** Bigger steps, a new leg order and a backward lean, all at once. It got worse, and I couldn't tell which change did it. After that I changed one thing at a time.

### 6. Weak batteries, and legs that were backward

<img src="media/06-leg-direction.webp" width="480" alt="The dog held in one hand while all the legs swing back, then forward"/>

- **What's wrong:** This test tells all four feet to point to the front, wait, then point to the back. They do the opposite. When they swing forward, one front leg also gets there before the other.
- **Why:** There were two separate problems.
  - **Power:** Every leg worked by itself, but some dropped out when all four moved. The AA batteries were running down and couldn't drive four servos at once.
  - **Direction:** The sign for every leg was flipped in the code, so "forward" pushed the dog backward. I only noticed this when I went back over the clip later.
- **Fix:** I put in four new AAs and slowed the walk down so it asks less of the batteries. Later I flipped all four signs.

### 7. It went almost straight, for the wrong reason

<img src="media/07-uneven-steps.webp" width="480" alt="The dog shuffling on a mat with uneven steps"/>

- **What's wrong:** It looks nearly straight, but the legs don't swing by the same amount and it mostly shuffles on the spot.
- **Why:** To stop it from turning, I had cut the left legs down to 40% of the right legs' step. That covered up the weak batteries and the backward legs instead of fixing them.
- **Fix:** Once the batteries and directions were right, I set both sides back to equal. With 16-degree steps the back-left leg couldn't keep up under the weight and the dog fell, so I dropped every leg to 10 degrees and set the starting positions again.

The result is the walk in the [demonstration](#demonstration) at the top.

---

## Walking Gait

Each call to `step()` moves one leg at a time while the other three hold the body up. Then all four push back together, slowly, which moves the body and is easier on the batteries.

```mermaid
flowchart LR
    A(["step()"]) --> B["Front-left<br/>swings forward"]
    B --> C["Back-right<br/>swings forward"]
    C --> D["Front-right<br/>swings forward"]
    D --> E["Back-left<br/>swings forward"]
    E --> F["All four<br/>push back slowly"]
    F --> A

    style A fill:#A8105F,stroke:#F5C400,color:#fff
    style F fill:#2B0519,stroke:#F5C400,color:#fff
```

<details>
<summary><b>Other walks I tried</b></summary>

<br/>

| Walk | What happened |
|:--|:--|
| Trot (diagonal legs together) | Fell over, though the legs were still loose then |
| Bound (front pair, then back pair) | Two servos dropped out during the test |
| Continuous crawl | Worse than the simple walk |
| Slow, smooth leg swings | Slipped backward, because the feet gripped on the way forward |

</details>

---

## Wiring

| Part | Connects to |
|:--|:--|
| Front-left servo signal | `GP10` |
| Front-right servo signal | `GP11` |
| Back-left servo signal | `GP12` |
| Back-right servo signal | `GP13` |
| OLED SDA / SCL | `GP4` / `GP5` |
| OLED VCC / GND | `3V3` / `GND` |
| All servo power wires | AA pack + and - |
| AA pack - | Also to a Pico `GND` |

The Pico is powered over USB. Don't connect the AA pack's + to the Pico: four fresh AAs can go over its 5.5 V limit.

---

## Hardware

| Component | Role |
|:--|:--|
| Raspberry Pi Pico | Runs the walking code and the face |
| 4 x micro servos with plastic arms | One per leg |
| 128x64 I2C OLED (SSD1306) | Animated eyes |
| 4 x AA batteries | Servo power |
| LEGO Technic beams | Frame and legs |
| Rubber bands | Hold each leg to its servo arm |
| Breadboard and jumper wires | Connections |

---

## Installation and Setup

### Step 1: Copy the Files

Put MicroPython on the Pico, then copy the files over with [mpremote](https://docs.micropython.org/en/latest/reference/mpremote.html):

```bash
mpremote cp walk.py faces.py trim.json :
mpremote
```

### Step 2: Set the Legs

At the `>>>` prompt. The dog stands up as soon as `walk` is imported, so keep your fingers clear.

```python
import walk
walk.tune()              # nudge each leg, then type save and quit
```

`trim.json` holds the starting positions for my dog's legs. Yours will be different, so do this before walking.

### Step 3: Walk

```python
walk.go(8)               # 8 steps forward
walk.go(8, -1, -1)       # backward
walk.stand()

import faces
faces.show('happy')      # one face
faces.run()              # loop through all of them
```

<details>
<summary><b>Tunable values</b></summary>

<br/>

| Value | Location | Purpose |
|:--|:--|:--|
| `SWING = 10` | `walk.py` | Degrees each leg swings either way |
| `POWER = [1.0, 1.0]` | `walk.py` | Step size of the left and right legs, for steering |
| `SIGN = [-1, 1, -1, 1]` | `walk.py` | Flips a leg that swings the wrong way |
| `COL_OFFSET = 0` | `faces.py` | Set to `2` if the picture is shifted sideways |

</details>

---

## Known Limitations

- **No foot lift.** One servo per leg can only swing it, so the feet drag on the way forward.
- **Little grip.** The feet are bare plastic, so part of every step is lost to sliding.
- **Tethered.** The Pico still needs a USB cable, and walking has to be started by hand.

---

## Future Improvements

Planned for the next versions:

- Rubber on the feet for more grip
- Separate power for the Pico, and walking as soon as it's switched on
- A second servo per leg, so it can lift its feet

---

## Contributing

Found a fault in the code, the wiring or this README? Please open a [pull request](https://github.com/AdyaaKhera/robot-dog/pulls) with the fix and a short note on what was wrong.

---

## Repository Structure

```text
robot-dog/
├── walk.py       # Walking, standing and setting the leg positions
├── faces.py      # Animated OLED eyes
├── trim.json     # Saved starting position for each leg, in degrees
├── media/        # Clips used in this README
└── README.md
```

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:F5C400,50:A8105F,100:2B0519&height=120&section=footer" width="100%" alt=""/>
