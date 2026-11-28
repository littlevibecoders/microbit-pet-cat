# The prompts we used

These are the real prompts from the video. The first one was **spoken** into Claude with
the microphone button, so it reads like talking, not like writing. We fixed three words the
microphone misheard ("Betty" → Bitty, "feedinit" → feeding it, "weigh it down" → lay it
down). Everything else is exactly as it was transcribed. That's the point: you don't need
perfect sentences, you need **clues**.

## 1. The whole pet, in one go

> I want to make a pet cat on my microbit. Its name is Bitty, and the lights are its face.
> When I touch the gold logo, that's petting its head. It smiles and purrs if I keep holding
> it. It shows a heart. If I shake it, it gets angry and hisses. If I clap, it gets surprised
> and starts going boinging around for 30 seconds. Button A is for feeding it. It goes chomp,
> chomp, chomp. Button B is for tickling it. It giggles and wriggles. If I lay it down flat,
> it yawns and falls asleep. When I stand it up, it wakes up and meows. And if no one plays
> it for 5 minutes, it gets sad and falls asleep by itself.

**What each part told the AI:**

| The kid said | The AI made |
|---|---|
| "the lights are its face" | A calm face on the 5 × 5 lights that blinks every few seconds |
| "touch the gold logo, that's petting its head. It smiles and purrs" | A happy face and a purr sound. Keep touching and a heart beats, big and small. |
| "If I shake it, it gets angry and hisses" | An angry face and a hiss. Shaking it awake makes it angry too. |
| "If I clap, it gets surprised and starts going boinging around" | A surprised face that hops around the screen with a *boing* sound |
| "Button A is for feeding it... Button B is for tickling it" | A chomping mouth for **A**, giggles and a wriggle for **B** |
| "If I lay it down flat, it yawns and falls asleep" | After 2 seconds lying flat: a yawn, a sleepy face, and the lights dim |
| "When I stand it up, it wakes up and meows" | Standing it up after a nap wakes it with a meow |
| "if no one plays it for 5 minutes, it gets sad" | A 5-minute timer that resets every time you play. Then a sad face and a nap. |

The AI also added things nobody asked for: Bitty ignores its own meows for a moment so it
doesn't hear itself as a clap, and it waits a tiny bit after a loud sound so a button click
isn't mistaken for one. If you don't like a surprise, just say so in the next prompt.

## 2. A body for Bitty

> Can you make a case for the Bitty on this 3D printer?

The AI designed the cat body with code: a slot at the front for the micro:bit, a
compartment at the back for the batteries, pointy ears, whiskers and little feet. It used
the micro:bit's official measurements and checked in code that the board, the buttons and
the battery holder all fit before making the print files. A grown-up had asked it for a
first version while the kit was arriving, so this time it checked that design and got it
ready for our printer.

## 3. Test it, then say what to change

After trying Bitty for real, the boinging went on too long:

> overall it works but 30 sec is too long, make it like 5 seconds otherwise its stuck in
> that mode for a long time

The AI changed one number in the code (`BOING_TIME`) and put the new version on the
micro:bit. That's how vibe coding goes: try it, then say what to change.

## Try it yourself

Pick an animal, then give it one rule for each thing it can sense: the buttons, the logo,
shaking, tilting, sound and time. For example:

> Make a pet puppy on my micro:bit. The lights are its face. If I press A, it wags its tail.
> If I press B, it sits. If I clap, it barks and jumps. If I tilt it left or right, it rolls
> over. If I touch the gold logo, it pants happily and shows a heart. If no one plays with it
> for 2 minutes, it whines and curls up to sleep.

Then try it, and tell the AI what to fix: *"The bark is too loud"*, *"Make it jump higher"*,
*"I want it to fall asleep faster."*
