// Bitty the micro:bit cat (for micro:bit V2)
// The lights are its face.
//
// Pet its head (touch the gold logo) -> it smiles and purrs. Keep holding: a beating heart.
// Shake it                           -> angry face and a hiss.
// Clap                               -> surprised, then it boings around for 5 seconds.
// Button A                           -> feed it: chomp, chomp, chomp.
// Button B                           -> tickle it: it giggles and wriggles.
// Lay it down flat                   -> it yawns and falls asleep.
// Stand it up                        -> it wakes up and meows.
// Nobody plays with it for 5 minutes -> it gets sad and falls asleep by itself.
//                                       Touch the logo or press a button to wake it.

// Change these numbers to change how Bitty behaves (1000 = 1 second).
let BOING_TIME = 5 * 1000        // how long it boings around after a clap
let LONELY_TIME = 5 * 60 * 1000  // how long with nobody playing before it gets sad and naps
let FLAT_TIME = 2000             // how long it has to lie flat before it falls asleep
let CLAP_LEVEL = 170             // raise this if Bitty jumps at talking, lower it if claps are missed

let asleep = false
let busy = false
let lyingDown = false
let stayAwakeFlat = false
let flatTime = 0
let lastPlayed = 0
let lastBlink = 0
let quietUntil = 0
let purrs = 0
let x = 0
let nextX = 0
let hop = [-1, -2, -1, 0, 1, 0]

// ---------- Faces ----------

// The face Bitty wears when nothing is happening.
function calmFace () {
    basic.showLeds(`
        . . . . .
        . # . # .
        . . . . .
        . # # # .
        . . . . .
        `, 0)
}

// Sleepy eyes and a big open mouth.
function yawnFace () {
    basic.showLeds(`
        . . . . .
        # # . # #
        . . # . .
        . # . # .
        . . # . .
        `, 0)
}

// Turn on one light, but only if it is on the screen.
function dot (px: number, py: number) {
    if (px >= 0 && px <= 4 && py >= 0 && py <= 4) {
        led.plot(px, py)
    }
}

// The surprised face, moved left/right by dx and up/down by dy.
function surprisedFaceAt (dx: number, dy: number) {
    basic.clearScreen()
    dot(1 + dx, 0 + dy)
    dot(3 + dx, 0 + dy)
    dot(2 + dx, 2 + dy)
    dot(1 + dx, 3 + dy)
    dot(3 + dx, 3 + dy)
    dot(2 + dx, 4 + dy)
}

// ---------- Sounds ----------

function purr () {
    music.play(music.createSoundExpression(WaveShape.Sawtooth, 95, 80, 150, 110, 450, SoundExpressionEffect.Tremolo, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
    music.play(music.createSoundExpression(WaveShape.Sawtooth, 75, 90, 110, 150, 350, SoundExpressionEffect.Tremolo, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
}

function meow () {
    music.play(music.createSoundExpression(WaveShape.Sine, 620, 1150, 120, 255, 180, SoundExpressionEffect.None, InterpolationCurve.Curve), music.PlaybackMode.UntilDone)
    music.play(music.createSoundExpression(WaveShape.Sine, 1150, 700, 255, 0, 380, SoundExpressionEffect.Vibrato, InterpolationCurve.Logarithmic), music.PlaybackMode.UntilDone)
}

function hiss () {
    music.play(music.createSoundExpression(WaveShape.Noise, 3200, 1800, 220, 0, 450, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
    music.play(music.createSoundExpression(WaveShape.Square, 190, 110, 200, 120, 700, SoundExpressionEffect.Warble, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
}

// A quick "mrrp?!" when the clap makes it jump.
function startle () {
    music.play(music.createSoundExpression(WaveShape.Sine, 450, 1500, 255, 180, 160, SoundExpressionEffect.None, InterpolationCurve.Curve), music.PlaybackMode.UntilDone)
}

// One short boing. It is shorter than a hop so the boings never pile up.
function boing () {
    music.play(music.createSoundExpression(WaveShape.Sine, 160, 640, 255, 60, 300, SoundExpressionEffect.Vibrato, InterpolationCurve.Curve), music.PlaybackMode.InBackground)
}

function chomp () {
    music.play(music.createSoundExpression(WaveShape.Noise, 700, 150, 255, 0, 110, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.InBackground)
}

// ---------- Helpers ----------

// Call at the start of every reaction.
function startReaction () {
    busy = true
    lastPlayed = input.runningTime()
}

// Call at the end of every reaction. Bitty ignores its own noises for a moment.
function endReaction () {
    calmFace()
    lastPlayed = input.runningTime()
    lastBlink = lastPlayed
    quietUntil = lastPlayed + 700
    busy = false
}

// Wake up without making a fuss (used when something else happens straight after).
function wakeQuietly () {
    asleep = false
    lyingDown = false
    led.setBrightness(255)
    // Woken while still lying flat? Stay awake until someone picks it up.
    stayAwakeFlat = input.isGesture(Gesture.ScreenUp)
}

// Wake up with a meow.
function wakeUp () {
    startReaction()
    wakeQuietly()
    basic.showIcon(IconNames.Surprised, 300)
    meow()
    endReaction()
}

// Yawn and go to sleep with the lights dimmed.
function fallAsleep (onItsBack: boolean) {
    busy = true
    yawnFace()
    music.play(music.builtinPlayableSoundEffect(soundExpression.yawn), music.PlaybackMode.UntilDone)
    asleep = true
    lyingDown = onItsBack
    flatTime = 0
    led.setBrightness(40)
    basic.showIcon(IconNames.Asleep, 0)
    busy = false
}

// Nobody played for a long time: sad face, a sad sound, then a nap.
function getLonely () {
    busy = true
    basic.showIcon(IconNames.Sad, 0)
    music.play(music.builtinPlayableSoundEffect(soundExpression.sad), music.PlaybackMode.UntilDone)
    basic.pause(2000)
    fallAsleep(false)
}

// Hop around the screen, boing, boing, boing.
function boingAround () {
    let start = input.runningTime()
    x = 0
    while (input.runningTime() - start < BOING_TIME) {
        // Pick where to land: one step left, one step right, or the same place.
        nextX = x + randint(-1, 1)
        if (nextX < -1) {
            nextX = -1
        }
        if (nextX > 1) {
            nextX = 1
        }
        boing()
        // Up into the air, across, and squish back down.
        for (let i = 0; i < hop.length; i++) {
            if (i < 2) {
                surprisedFaceAt(x, hop[i])
            } else {
                surprisedFaceAt(nextX, hop[i])
            }
            basic.pause(70)
        }
        x = nextX
        basic.pause(60)
    }
}

// ---------- What Bitty does ----------

// Pet its head: smile and purr. Keep your finger there for a beating heart.
input.onLogoEvent(TouchButtonEvent.Touched, function () {
    if (busy) {
        return
    }
    if (asleep) {
        wakeUp()
        return
    }
    startReaction()
    basic.showIcon(IconNames.Happy, 0)
    purr()
    purrs = 0
    while (input.logoIsPressed()) {
        if (purrs % 2 == 0) {
            basic.showIcon(IconNames.Heart, 0)
        } else {
            basic.showIcon(IconNames.SmallHeart, 0)
        }
        purr()
        purrs += 1
    }
    basic.showIcon(IconNames.Happy, 500)
    endReaction()
})

// Shake: angry face and a hiss. (Shaking it awake makes it angry too.)
input.onGesture(Gesture.Shake, function () {
    if (busy) {
        return
    }
    startReaction()
    if (asleep) {
        wakeQuietly()
    }
    basic.showIcon(IconNames.Angry, 0)
    hiss()
    basic.pause(400)
    endReaction()
})

// Clap: surprised, then boing around for 5 seconds.
// The short wait lets a button press claim the moment first, so a button click is not heard as a clap.
input.onSound(DetectedSound.Loud, function () {
    basic.pause(150)
    if (asleep || busy || input.runningTime() < quietUntil) {
        return
    }
    if (input.buttonIsPressed(Button.A) || input.buttonIsPressed(Button.B) || input.logoIsPressed()) {
        return
    }
    startReaction()
    basic.showIcon(IconNames.Surprised, 0)
    startle()
    basic.pause(400)
    boingAround()
    endReaction()
})

// Button A: feed it. Chomp, chomp, chomp.
input.onButtonPressed(Button.A, function () {
    if (busy) {
        return
    }
    if (asleep) {
        wakeUp()
        return
    }
    startReaction()
    for (let j = 0; j < 3; j++) {
        basic.showLeds(`
            . . . . .
            . # . # .
            . # # # .
            . # . # .
            . # # # .
            `, 200)
        chomp()
        calmFace()
        basic.pause(200)
    }
    basic.showIcon(IconNames.Happy, 600)
    endReaction()
})

// Button B: tickle it. It giggles and wriggles.
input.onButtonPressed(Button.B, function () {
    if (busy) {
        return
    }
    if (asleep) {
        wakeUp()
        return
    }
    startReaction()
    music.play(music.builtinPlayableSoundEffect(soundExpression.giggle), music.PlaybackMode.InBackground)
    for (let k = 0; k < 3; k++) {
        basic.showLeds(`
            . . . . .
            # . # . .
            . . . . .
            # . . # .
            . # # . .
            `, 150)
        basic.showLeds(`
            . . . . .
            . . # . #
            . . . . .
            . # . . #
            . . # # .
            `, 150)
    }
    basic.showIcon(IconNames.Happy, 600)
    endReaction()
})

// Four times a second: lying down, standing up, getting lonely, and blinking.
loops.everyInterval(250, function () {
    if (busy) {
        return
    }
    if (asleep) {
        // Asleep: once it has been lying down, standing it up wakes it.
        if (!(input.isGesture(Gesture.LogoUp))) {
            lyingDown = true
        } else if (lyingDown) {
            wakeUp()
        }
        return
    }
    // Lying flat for a little while: time for a nap.
    if (input.isGesture(Gesture.ScreenUp)) {
        if (!(stayAwakeFlat)) {
            flatTime += 250
            if (flatTime >= FLAT_TIME) {
                fallAsleep(true)
                return
            }
        }
    } else {
        flatTime = 0
        stayAwakeFlat = false
    }
    // Nobody has played for a long time.
    if (input.runningTime() - lastPlayed > LONELY_TIME) {
        getLonely()
        return
    }
    // Blink now and then.
    if (input.runningTime() - lastBlink > 4000) {
        lastBlink = input.runningTime()
        basic.showIcon(IconNames.Asleep, 150)
        if (!(asleep) && !(busy)) {
            calmFace()
        }
    }
})

// ---------- Start up ----------
busy = true
input.setSoundThreshold(SoundThreshold.Loud, CLAP_LEVEL)
led.setBrightness(255)
calmFace()
meow()
lastPlayed = input.runningTime()
lastBlink = lastPlayed
quietUntil = lastPlayed + 700
busy = false
