<div align="center">
 
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2B0519,50:A8105F,100:F5C400&height=220&section=header&text=Robot%20Dog&fontSize=72&fontColor=ffffff&fontAlignY=38&desc=A%20LEGO%20Technic%20Quadruped%20on%20a%20Raspberry%20Pi%20Pico&descAlignY=60&descSize=17&animation=fadeIn" width="100%" alt="Robot Dog banner"/>
 
<a href="https://github.com/AdyaaKhera/robot-dog">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1000&color=D4187A&center=true&vCenter=true&width=640&lines=Four+legs%2C+one+servo+each;Driven+from+a+page+in+your+browser;A+3D+model+that+moves+with+the+dog;Five+tricks+and+eight+faces;Every+failure+filmed+and+fixed" alt="Project capabilities" />
</a>
 
<br/>
 
![Board](https://img.shields.io/badge/Board-Raspberry_Pi_Pico-A8105F?style=for-the-badge&logo=raspberrypi&logoColor=white)
![Language](https://img.shields.io/badge/Language-MicroPython-2B0519?style=for-the-badge&logo=micropython&logoColor=white)
![Actuation](https://img.shields.io/badge/Actuation-4_Micro_Servos-A8105F?style=for-the-badge)
![Display](https://img.shields.io/badge/Display-128x64_OLED-2B0519?style=for-the-badge)
![Frame](https://img.shields.io/badge/Frame-LEGO_Technic-F5C400?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-In_Progress-D4187A?style=for-the-badge)
 
**[Overview](#overview)** · **[Demonstration](#demonstration)** · **[3D Model](#3d-model)** · **[Control Page](#control-page)** · **[Tricks](#tricks)** · **[Faces](#faces)** · **[What Went Wrong](#what-went-wrong-and-how-i-fixed-it)** · **[Walking Gait](#walking-gait)** · **[Wiring](#wiring)** · **[Setup](#installation-and-setup)** · **[Known Limitations](#known-limitations)** · **[Contributing](#contributing)**
 
</div>
 
---
 
## Overview
 
> A small four-legged robot built from LEGO Technic, four micro servos and a Raspberry Pi Pico, with an OLED screen for a face. It walks, turns, does tricks and makes faces, all from a control page in the browser. Each leg has a single servo, so it can swing its legs but can't lift its feet. Getting it to walk took a day of falling over, slipping and going the wrong way, and this README shows each of those failures and what fixed it.
 
**This project is in progress.** I'll keep adding new versions and more capabilities. If you find a fault, please [open a pull request](#contributing).
 
<table>
<tr>
<td align="center" width="33%"><b>Walking</b><br/><sub>Forward, backward, and turning left or right</sub></td>
<td align="center" width="33%"><b>Control Page</b><br/><sub>Drive it over USB from Chrome or Edge, with no commands to type</sub></td>
<td align="center" width="33%"><b>3D Model</b><br/><sub>A digital copy that acts out each move with the real dog</sub></td>
</tr>
<tr>
<td align="center" width="33%"><b>Tricks</b><br/><sub>Wiggle, sit, bow, dance and nap</sub></td>
<td align="center" width="33%"><b>Animated Eyes</b><br/><sub>Normal, blink, happy, love, angry, sad, surprised and sleepy</sub></td>
<td align="center" width="33%"><b>Leg Tuning</b><br/><sub>Nudge each leg a few degrees and save its starting position</sub></td>
</tr>
</table>
 
---
 
## Demonstration
 
<div align="center">
 
<img src="media/08-walking.webp" width="720" alt="The robot dog walking toward the camera"/>
 
*The final walk, at 2x speed. All four legs take equal steps, and it goes toward its face.*
 
</div>
 
---
 
## 3D Model
 
<div align="center">
 
<a href="media/robot-dog.stl"><img src="media/3d-model.webp" width="720" alt="The 3D model of the robot dog turning all the way around"/></a>
 
**[Open the 3D model and spin it yourself](media/robot-dog.stl)**
 
</div>
 
The model is built part by part to match the real dog: the magenta Technic frames, bent yellow legs, blue servos, rubber bands, breadboard, Pico and screen. The wiring is left out.
 
It's the same model that moves on the [control page](#control-page), where you can also drag it around in full color. The link above opens it in GitHub's own viewer, which shows the shape in one color.
 
---
 
## Control Page
 
<div align="center">
 
<img src="media/interface.webp" width="860" alt="The control page, with drive buttons on the left, the 3D dog in the middle, faces below and tricks on the right"/>
 
</div>
 
[`robot-dog-controller.html`](robot-dog-controller.html) is one file that runs the whole dog. It talks to the Pico over the USB cable, so there's nothing to type and it works without internet.
 
| Control | What it does |
|:--|:--|
| **Drive buttons or arrow keys** | Hold to keep walking, tap for one step |
| **Stop or Esc** | Interrupts a walk or trick and stands the dog up |
| **Straighten forward** | Slide it if the dog drifts to one side. The setting is saved on the Pico |
| **Tricks and Faces** | Click one, and the real dog and the 3D dog do it together |
 
It needs Chrome or Edge on a computer. See [Setup](#installation-and-setup) to get started.
 
---
 
## Tricks
 
Each recording of the real dog is next to the same trick on the control page. The 3D dog exaggerates the poses a little so they're easier to see.
 
### Wiggle
 
The left and right legs swing opposite ways, so the body twists from side to side.
 
| The real dog | The control page |
|:--:|:--:|
| <img src="media/trick-wiggle.webp" width="400" alt="The robot dog doing the wiggle trick"/> | <img src="media/trick-wiggle-interface.webp" width="400" alt="The control page doing the wiggle trick, with the 3D dog copying the move"/> |
 
### Sit
 
The back feet slide back to lower the rear, then it stands up again.
 
| The real dog | The control page |
|:--:|:--:|
| <img src="media/trick-sit.webp" width="400" alt="The robot dog doing the sit trick"/> | <img src="media/trick-sit-interface.webp" width="400" alt="The control page doing the sit trick, with the 3D dog copying the move"/> |
 
### Bow
 
The front feet slide forward, so the nose dips.
 
| The real dog | The control page |
|:--:|:--:|
| <img src="media/trick-bow.webp" width="400" alt="The robot dog doing the bow trick"/> | <img src="media/trick-bow-interface.webp" width="400" alt="The control page doing the bow trick, with the 3D dog copying the move"/> |
 
### Dance
 
It dips its nose, then its rear, then wiggles, and does it all again. Its eyes switch between happy and hearts.
 
| The real dog | The control page |
|:--:|:--:|
| <img src="media/trick-dance.webp" width="400" alt="The robot dog doing the dance trick"/> | <img src="media/trick-dance-interface.webp" width="400" alt="The control page doing the dance trick, with the 3D dog copying the move"/> |
 
### Nap
 
Its eyes go sleepy and its feet slide apart until the body sinks. Then it wakes up surprised and stands.
 
| The real dog | The control page |
|:--:|:--:|
| <img src="media/trick-nap.webp" width="400" alt="The robot dog doing the nap trick"/> | <img src="media/trick-nap-interface.webp" width="400" alt="The control page doing the nap trick, with the 3D dog copying the move"/> |
 
---
 
## Faces
 
The 3D dog shows the same eyes as the real screen.
 
|  | **Normal** | **Blink** | **Happy** | **Love** |
|:--|:--:|:--:|:--:|:--:|
| Real | <img src="media/face-normal.webp" width="190" alt="Normal eyes on the robot dog"/> | <img src="media/face-blink.webp" width="190" alt="Blink eyes on the robot dog"/> | <img src="media/face-happy.webp" width="190" alt="Happy eyes on the robot dog"/> | <img src="media/face-love.webp" width="190" alt="Love eyes on the robot dog"/> |
| 3D | <img src="media/face-normal-interface.webp" width="190" alt="Normal eyes on the 3D model"/> | <img src="media/face-blink-interface.webp" width="190" alt="Blink eyes on the 3D model"/> | <img src="media/face-happy-interface.webp" width="190" alt="Happy eyes on the 3D model"/> | <img src="media/face-love-interface.webp" width="190" alt="Love eyes on the 3D model"/> |
 
|  | **Angry** | **Sad** | **Surprised** | **Sleepy** |
|:--|:--:|:--:|:--:|:--:|
| Real | <img src="media/face-angry.webp" width="190" alt="Angry eyes on the robot dog"/> | <img src="media/face-sad.webp" width="190" alt="Sad eyes on the robot dog"/> | <img src="media/face-surprised.webp" width="190" alt="Surprised eyes on the robot dog"/> | <img src="media/face-sleepy.webp" width="190" alt="Sleepy eyes on the robot dog"/> |
| 3D | <img src="media/face-angry-interface.webp" width="190" alt="Angry eyes on the 3D model"/> | <img src="media/face-sad-interface.webp" width="190" alt="Sad eyes on the 3D model"/> | <img src="media/face-surprised-interface.webp" width="190" alt="Surprised eyes on the 3D model"/> | <img src="media/face-sleepy-interface.webp" width="190" alt="Sleepy eyes on the 3D model"/> |
 
---
 
## What Went Wrong and How I Fixed It
 
These are the clips I filmed along the way, in order. They all play at normal speed. The last one has no clip.
 
| # | What I saw | Cause | Fix |
|:--:|:--|:--|:--|
| 1 | Legs didn't swing together | Smooth LEGO holes slipping on the servo shafts | Not caught yet |
| 2 | Sat down on the table | Slipping legs, and a test that moves all four at once | Refitted the legs, which didn't last |
| 3 | Tipped over | Legs still slipping | Stopped changing code, fixed the legs |
| 4 | Legs held | | Servo arms and rubber bands |
| 5 | Crept and turned | Plastic feet sliding on wood | Changed one thing at a time |
| 6 | Legs dropped out and pointed the wrong way | Weak batteries, and flipped signs in the code | New batteries, then corrected signs |
| 7 | Nearly straight, but uneven | A steering setting hiding the real faults | Equal, smaller steps |
| 8 | Walked in place when going backward | Most likely the feet gripping on the way back | Quick leg snaps, slow push, feet further back |
 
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
 
### 8. It couldn't walk backward
 
- **What's wrong:** The legs moved, but the dog stayed where it was.
- **Why:** Backward was the forward walk with the steps flipped. The likely cause is that each foot gripped the floor while it swung back, which cancelled out the push.
- **What I tried:** Five versions with different step sizes, speeds and leans, tested one after another on the real dog.
- **Fix:** The best one snaps each leg back quickly so the foot slips, then pushes slowly with all four. It also keeps the feet a little further back under the body.
 
---
 
## Walking Gait
 
### Forward
 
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
 
### Backward
 
Going backward isn't the forward walk in reverse. The legs go in a different order, and each one snaps back at full speed instead of swinging.
 
```mermaid
flowchart LR
    A(["step_back()"]) --> B["Back-left<br/>snaps back"]
    B --> C["Front-right<br/>snaps back"]
    C --> D["Back-right<br/>snaps back"]
    D --> E["Front-left<br/>snaps back"]
    E --> F["All four<br/>push forward slowly"]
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
| Raspberry Pi Pico | Runs the walking, tricks and face |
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
pip install mpremote
git clone https://github.com/AdyaaKhera/robot-dog
cd robot-dog
mpremote cp walk.py tricks.py faces.py trim.json :
```
 
### Step 2: Set the Legs
 
`trim.json` holds the starting positions for my dog's legs. Yours will be different, so do this before walking. Turn on the battery pack, run `mpremote`, and type this at the `>>>` prompt. The dog stands up as soon as `walk` is imported, so keep your fingers clear.
 
```python
import walk
walk.tune()              # nudge each leg, then type save and quit
```
 
Press `Ctrl+]` to leave.
 
### Step 3: Open the Control Page
 
1. Close `mpremote`, Thonny and anything else using the Pico. Only one program can use it at a time.
2. Open `robot-dog-controller.html` in Chrome or Edge.
3. Click **Connect** and pick the Pico. The dog stands up.
 
The page carries its own copy of `walk.py` and `tricks.py`, and puts them on the Pico if the ones there are missing or older. It never changes `trim.json`.
 
<details>
<summary><b>Run it from the terminal instead</b></summary>
 
<br/>
 
Run `mpremote`, then:
 
```python
import walk
walk.go(8)               # 8 steps forward
walk.go(8, -1, -1)       # backward
walk.go(4, 1, -1)        # turn right
walk.stand()
 
import tricks
tricks.do('wiggle')      # or sit, bow, dance, nap
tricks.face('blink')     # any face
 
import faces
faces.run()              # loop through the faces, Ctrl+C to stop
```
 
</details>
 
<details>
<summary><b>Tunable values</b></summary>
 
<br/>
 
| Value | Location | Purpose |
|:--|:--|:--|
| `SWING = 10` | `walk.py` | Degrees each leg swings either way going forward |
| `POWER = [1.0, 1.0]` | `walk.py` | Step size of the left and right legs. The slider on the control page is easier |
| `BACK_SWING = 15` | `walk.py` | Degrees each leg swings either way going backward |
| `BACK_LEAN = -10` | `walk.py` | How far back the feet sit when going backward |
| `BACK_FLICK = 120` | `walk.py` | Milliseconds for each leg to snap back |
| `BACK_PUSH = 1000` | `walk.py` | Milliseconds for the slow push backward |
| `SIGN = [-1, 1, -1, 1]` | `walk.py` | Flips a leg that swings the wrong way |
| `REACH = 30` | `tricks.py` | Biggest lean in a trick. Lower it if the dog falls |
| `COL_OFFSET = 0` | `faces.py` | Set to `2` if the picture is shifted sideways |
 
</details>
 
---
 
## Known Limitations
 
- **No foot lift.** One servo per leg can only swing it, so the feet drag on the way forward.
- **Little grip.** The feet are bare plastic, so part of every step is lost to sliding.
- **Tethered.** The Pico still needs a USB cable, so it can only go as far as the cable.
- **Timed 3D model.** The model plays each move on a timer, so it can't show a slip or a fall.
 
---
 
## Future Improvements
 
Planned for the next versions:

- A 3D printed body
- Better wire management or using a PCB
- Improved feet design
- Better/multiple gaits for working and tricks
- Voice operation
- Power supply for Pico
 
---
 
## Contributing
 
I am still working on improving this project and I know there are many things that can be done better. So if you have a good idea please reach out, or if you found a fault in the code, the wiring or this README, please open a [pull request](https://github.com/AdyaaKhera/robot-dog/pulls) with the fix and a short note on what was wrong. 

Thank you! I hope you like this project.
 
---
 
## Repository Structure
 
```text
robot-dog/
├── robot-dog-controller.html   # Control page with the 3D model
├── walk.py                     # Walking, standing and setting the leg positions
├── tricks.py                   # Wiggle, sit, bow, dance and nap
├── faces.py                    # Animated OLED eyes
├── trim.json                   # Saved starting position for each leg, in degrees
├── media/                      # Clips, screenshots and robot-dog.stl
└── README.md
```
 
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:F5C400,50:A8105F,100:2B0519&height=120&section=footer" width="100%" alt=""/>