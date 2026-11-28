# 🐱 Bitty, the micro:bit Pet Cat

An 8-year-old turned a tiny computer called a **micro:bit** into a pet cat named Bitty,
**just by talking to AI**. That's called *vibe coding*.

Bitty's lights are its face. Pet its head and it purrs. Shake it and it hisses. Clap and it
boings around the screen. Lay it down flat and it yawns and falls asleep. Then the AI
designed a cat body for it too, and we 3D printed it.

### ⬇️ [Download Bitty's program](https://github.com/littlevibecoders/microbit-pet-cat/releases/latest/download/bitty.hex) · 🖨️ [The 3D files](3d-print/) (also [on MakerWorld](https://makerworld.com/en/models/3702515-bitty-micro-bit-v2-pet-cat-body-free-code)) · 📺 [Watch the video](https://youtu.be/kGbiXrkjl-k)

![A crayon drawing of a micro:bit dressed as a white cat with pointy ears, showing a red heart, next to the words "I vibe-coded a robot pet cat just by talking to AI"](docs/images/hero.jpg)

| | |
|---|---|
| ⏱️ Time | 5 minutes to put Bitty on your micro:bit · about 1½ hours to print the cat body |
| 🧒 Age | 6+ with a grown-up helping |
| 💲 Cost | Roughly $20–30 for a micro:bit V2 Go kit. The cat body uses about 40 g of plastic. |
| 🛠️ Skills | None! No soldering, no wires. The program is one file you drag across. |

---

## 📚 Contents

- [What's in the video](#whats-in-the-video)
- [Path A: put Bitty on your micro:bit](#path-a-put-bitty-on-your-microbit)
- [Path B: 3D print Bitty's body](#path-b-3d-print-bittys-body)
- [Path C: vibe-code your own pet](#path-c-vibe-code-your-own-pet-the-fun-way-)
- [How the code works](#how-the-code-works)
- [Troubleshooting](#troubleshooting)
- [For grown-ups](#for-grown-ups)
- [Credits & licence](#credits--licence)

## What's in the video

📺 **[Watch the video on YouTube](https://youtu.be/kGbiXrkjl-k)** (7½ minutes).

1. **Unboxing the micro:bit.** What every part does: 25 lights, 2 buttons, a touch sensor,
   a speaker and a microphone.
2. **Powering it up** with batteries, then with the USB cable.
3. **Vibe coding.** The kid says the whole pet cat out loud to the AI in one go.
4. **Code is just rules:** IF this happens, THEN do that.
5. **A 3D-printed cat body** that the AI designed.
6. **Meet Bitty!** Purring, hissing, boinging, falling asleep and meowing.

![The finished Bitty: a micro:bit slotted into a white 3D-printed cat body with pointy ears and little feet, its lights showing a happy face](docs/images/finished.jpg)

---

## Path A: put Bitty on your micro:bit

No coding and nothing to install. You need a **micro:bit V2** (see [how to tell](#which-microbit-do-i-have)).

1. Plug the micro:bit into a computer with the USB cable. A drive called **MICROBIT**
   appears, like a USB stick.
2. Download **[bitty.hex](https://github.com/littlevibecoders/microbit-pet-cat/releases/latest/download/bitty.hex)**.
3. Drag `bitty.hex` onto the **MICROBIT** drive. The light on the back flashes for a few
   seconds, then Bitty meows. That's it!

**Now play with Bitty:**

| Do this | Bitty does this |
|---|---|
| Touch the gold logo (pet its head) | Smiles and purrs. Keep holding for a beating heart ❤️ |
| Shake it | Angry face and a hiss 😾 |
| Clap | Surprised, then boings around the screen for 5 seconds |
| Press **A** (feed it) | Chomp, chomp, chomp |
| Press **B** (tickle it) | Giggles and wriggles |
| Lay it flat, lights facing up | After 2 seconds: a big yawn, then asleep 💤 |
| Stand it back up | Wakes up with a meow |
| Nobody plays with it for 5 minutes | Sad face, then it falls asleep by itself. Touch the logo or press a button to wake it. |

![Bitty after a clap: the surprised face hops left and right across the lights](docs/images/boing.gif)

**To take Bitty off the computer:** unplug the USB cable and plug in the battery pack
instead. Bitty remembers its program.

---

## Path B: 3D print Bitty's body

You **don't need a 3D printer**. Bitty works fine as a bare micro:bit. If you or a friend
has a printer (or a library or school makerspace does), the AI made a cat body with ears,
whiskers and feet. The micro:bit slides into the front and the batteries hide in the back.

### What you need

![A crayon drawing of the parts: a micro:bit, a battery holder for two AAA batteries, a USB cable and a 3D printer](docs/images/parts.jpg)

| Part | What it does | Where we got it |
|---|---|---|
| **BBC micro:bit V2** | The whole computer: lights, buttons, touch logo, speaker and microphone | We got a [micro:bit V2 Go kit on Amazon](https://www.amazon.com/dp/B0BP1J72RR). The [micro:bit website lists other sellers](https://microbit.org/buy/). |
| **Battery holder for 2 AAA batteries** (with a small white plug) | Power when Bitty isn't plugged into the computer | Comes in the Go kit |
| **2 AAA batteries** | | Come in the Go kit |
| **Micro-USB cable** | Puts the program on the micro:bit. It must be a *data* cable; some cheap ones only charge. | Comes in the Go kit |
| **A 3D printer and PLA plastic** *(optional)* | Prints the cat body | We used a Bambu Lab P1S and white PLA |
| A little **Blu-Tack** *(optional)* | Stops the battery holder sliding around | |

> These are plain links, not affiliate links. We don't earn anything if you buy.

### We printed it and tested it

Bitty's body was printed on our Bambu Lab P1S in white PLA, and the micro:bit and batteries
went in on the first try.

| Printing (the printer's own camera, sped up) | Fresh off the printer | Sliding the micro:bit in |
|---|---|---|
| ![The printer camera: the white cat body growing layer by layer on the print bed](docs/images/printing.gif) | ![The printed white cat body held in two hands, showing the ears and the front grooves](docs/images/printed-body.jpg) | ![Seen from above: two hands sliding the micro:bit into the printed body](docs/images/assembling.jpg) |

### The files

| File | What it is |
|---|---|
| [`3d-print/bitty_fit_test.stl`](3d-print/bitty_fit_test.stl) | A small test piece. **Print this first** (about 20 minutes) |
| [`3d-print/bitty_cat_body.stl`](3d-print/bitty_cat_body.stl) | The cat body, 81 × 38 × 70 mm (about 1 hour) |

**Got a Bambu Lab printer?** Bitty is also on [MakerWorld](https://makerworld.com/en/models/3702515-bitty-micro-bit-v2-pet-cat-body-free-code) with our P1S print profile
(0.2 mm layers, 3 walls, no supports), so you can print it straight from Bambu Studio or the
Bambu Handy app.

| The cat body | From the back | Cut in half (side view) |
|---|---|---|
| ![The cat body with a micro:bit in the front slot](docs/images/render-front.png) | ![The back of the body, with the battery compartment](docs/images/render-back.png) | ![A side cut: the micro:bit in the front grooves and the battery space behind it](docs/images/render-section.png) |

### Step by step

1. **Print the fit test.** Print `bitty_fit_test.stl` flat on the bed, exactly as it loads.
   PLA, 0.2 mm layers, no supports.

   ![The fit test piece: a short slice of the body with the grooves](docs/images/fit-test.png)

   Slide the micro:bit in from the top, lights facing the open front, gold strip at the
   bottom. It should go all the way down with a gentle push, stay put when you turn the
   piece upside down, and leave both buttons easy to press.
   - **Too tight?** Scrape the two tiny ridges inside the grooves with a fingernail.
   - **Too loose?** Put a small strip of tape on the back of the board at each side edge.
2. **Print the body.** Print `bitty_cat_body.stl` upright, as it loads. PLA, 0.2 mm
   layers, 3 walls, 15% infill, no supports.
3. **Batteries.** Put 2 AAA batteries in the holder and drop it into the back compartment.
   A bit of Blu-Tack stops it sliding.
4. **micro:bit.** Slide the micro:bit down into the grooves at the front.
5. **Plug in.** Push the white plug into the socket on the top edge of the board.
   Bitty wakes up and meows.

To switch Bitty off, pull the white plug out. The USB socket stays reachable at the top, so
you can load new programs without taking Bitty apart.

---

## Path C: vibe-code your own pet (the fun way) 🎤

This is the real point of the video. **You don't need to know how to code.** You need to
know what you want, and say it clearly.

**What we used:**
- **[Claude](https://claude.com/download)** in the Claude desktop app (the *Code* tab,
  which can make files on your computer), with a grown-up's account.
- The app's **microphone button**, so the kid could *say* the prompt instead of typing it.
  Any AI coding assistant that can write files will work. You can also paste the AI's code
  into [MakeCode](https://makecode.microbit.org) yourself.

**What happened:**

1. The kid pressed the microphone and described the whole pet in **one long prompt**
   (it's in **[PROMPTS.md](prompts/PROMPTS.md)**).
2. The AI wrote about **360 lines of code**, built it into a `.hex` file and copied it onto
   the micro:bit.
3. Second prompt: *"Can you make a case for the Bitty on this 3D printer?"* The AI
   designed the cat body with code, using the micro:bit's official measurements, checked
   that the board, buttons and batteries all fit, and got the files ready for our printer.
   (A grown-up had asked for a first version while the kit was arriving, so the AI checked
   that design and reused it.)
4. Then we tested it. The boinging went on for 30 seconds, which was too long, so we asked
   for 5 seconds instead. **Testing and then saying what to change is part of vibe coding.**

**Why the prompt worked: every sentence is one rule.**

| ❌ Vague | ✅ What the kid actually said |
|---|---|
| "Make a cat" | "The lights are its face" |
| "Make it react" | "When I touch the gold logo, that's petting its head. It smiles and purrs" |
| "Make it grumpy sometimes" | "If I shake it, it gets angry and hisses" |
| "Add sleeping" | "If I lay it down flat, it yawns and falls asleep. When I stand it up, it wakes up and meows" |
| "Make it need you" | "If no one plays with it for 5 minutes, it gets sad and falls asleep by itself" |

**Ideas to try next:** make a puppy that barks when you clap, a hamster that runs in a
wheel when you shake it, a pet that gets hungry if you don't press A for a while, or a
pet that dances when it hears music. Say it to the AI, try it, then say what to change.

---

## How the code works

Everything is in **one file**: [`code/bitty.ts`](code/bitty.ts). It's
[MakeCode](https://makecode.microbit.org) JavaScript, the same language behind the
micro:bit's blocks. [`code/bitty.hex`](code/bitty.hex) is the same program, packed up in the
micro:bit's own language.

Code is just rules: **IF this happens, THEN do that.**

```mermaid
flowchart TD
    A([Plug in: Bitty meows]) --> B[Awake: calm face, blinks now and then]
    B -->|touch the logo| C[Purr, heart] --> B
    B -->|shake| D[Angry face, hiss] --> B
    B -->|clap| E[Boing around for 5 seconds] --> B
    B -->|button A / button B| F[Chomp / giggle] --> B
    B -->|lie flat for 2 seconds| G[Yawn: asleep, lights dimmed]
    B -->|nobody plays for 5 minutes| H[Sad face] --> G
    G -->|stand it up, touch the logo or press a button| I[Wakes up and meows] --> B
    G -->|shake| D
```

**Numbers you can change.** They're at the top of `bitty.ts` (1000 = 1 second):

| Number | What it does |
|---|---|
| `BOING_TIME = 5 * 1000` | How long Bitty boings around after a clap. The kid first asked for 30 seconds; 5 felt better. |
| `LONELY_TIME = 5 * 60 * 1000` | How long with nobody playing before Bitty gets sad and naps (5 minutes) |
| `FLAT_TIME = 2000` | How long Bitty has to lie flat before it falls asleep |
| `CLAP_LEVEL = 170` | How loud a clap must be. Raise it if Bitty jumps when people talk; lower it if claps are missed. |

**To change the program:** go to [makecode.microbit.org](https://makecode.microbit.org),
click **Import**, choose `bitty.hex`, change a number, and click **Download**. Or make a new
project, switch to **JavaScript**, and paste in the code from `bitty.ts`.

A few things the AI added that nobody asked for: Bitty blinks every few seconds, ignores its
own meows for a moment (so it doesn't hear itself as a clap), and gets grumpy if you shake it
awake.

---

## Troubleshooting

| Problem | Try this |
|---|---|
| No **MICROBIT** drive appears | Try another USB cable (it must be a data cable) or another USB port. |
| A `FAIL.TXT` file appears on the drive | Unplug the micro:bit, plug it back in and drag `bitty.hex` across again. If it keeps failing, check you have a micro:bit **V2** ([how to tell](#which-microbit-do-i-have)). |
| The download opens a page full of numbers and letters | That's the program as text. Go back, right-click the link and choose **Save link as**. |
| No sound | Bitty needs a micro:bit **V2** (the V1 has no speaker). The speaker is on the back, so don't cover it. |
| Bitty jumps when people talk | Raise `CLAP_LEVEL` (try 200), then download again. |
| Claps don't work | Clap closer to Bitty, or lower `CLAP_LEVEL` (try 140). |
| Bitty falls asleep in your hand | It thinks it's lying flat. Hold it upright, lights facing you. |
| Bitty won't wake up | Stand it up, touch the gold logo or press a button. If it's on batteries, check the white plug is in. |
| The micro:bit is too tight or loose in the body | See the fit test tips in [Path B](#step-by-step). |

### Which micro:bit do I have?

The **V2** has a **gold logo** at the top of the front that you can touch, with a tiny
microphone light next to it, and a round speaker on the back. The older V1 has neither.

## For grown-ups

- **Privacy:** Bitty runs only on the micro:bit. No accounts, no app, no internet. It never
  turns on the micro:bit's radio or Bluetooth, and nothing is recorded or saved. The
  microphone only measures how loud it is, to hear claps.
- **Security:** `bitty.hex` is built with Microsoft MakeCode from `bitty.ts`. To check it,
  import the `.hex` into [makecode.microbit.org](https://makecode.microbit.org): it opens
  showing the same code. The Python scripts in [`3d-print/source/`](3d-print/source/) run
  only on your computer, download nothing, and only write the two `.stl` files (and preview
  pictures) next to themselves. You don't need them to print Bitty.
- **Safety:** everything runs on two AAA batteries or USB power. The micro:bit and batteries
  are small parts, so keep them away from little brothers and sisters. Help with the 3D
  printer (the nozzle and bed get very hot).
- **Comments and issues:** please don't post personal information (names, school, location,
  photos of kids).

**Changing the cat body:** [`make_bitty.py`](3d-print/source/make_bitty.py) builds both STL
files from numbers at its top (size, wall thickness, how tight the grooves are) and checks
that the micro:bit and battery holder fit. It needs Python 3 with `numpy` and `manifold3d`
(`pip install numpy manifold3d`, plus `pillow` for `render_preview.py`).

## Credits & licence

- **Code and 3D files:** [MIT License](LICENSE). Made by an 8-year-old by talking to
  Claude, with a grown-up helping. The cat body was designed by the AI from the kid's
  request.
- **Illustrations** in this README: made with Codex's image generator, in the crayon style
  of the video. The photos and GIFs are real, from the video shoot.
- **MakeCode** is made by Microsoft. *micro:bit is a trademark of the Micro:bit Educational
  Foundation. Other product names belong to their owners. We're not sponsored by any of
  them.*

---

Made by [Little Vibe Coders](https://github.com/littlevibecoders): kids building real things
with a little help from AI. ⚡
