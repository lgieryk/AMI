<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

## Project

Help Tigger turn webcam-tracked hand movements into an instrument or sound
effect. Tigger shapes its sound and the gestures that control it. The first
milestone is one playable sound controlled by one movement; another
instrument can follow if Tigger wants one. Synthesis is the supplied route,
but samples or another sound source may suit their idea better.

## First steps

1. Show a mirrored camera preview with both hands tracked. Let Tigger try
   slow and quick movements; assess tracking delay and consistency separately
   from preview smoothness. If useful, show separate camera and detection
   rates. Use this baseline to identify playing mechanics the platform can
   support before choosing an instrument; recheck as sound processing is added.
2. Ask which instrument or sound Tigger wants to explore. Musical tastes
   can help when they have no starting idea. Use the tracking trial to explain
   limitations and adapt ideas that need faster or more reliable detection.
   A guitar enthusiast might prefer controlling an effect to simulating
   the instrument itself.
3. Ask Tigger which movement should control the sound, then try it with a
   visible marker or trigger line. Check responsiveness for this mechanic
   before implementing its sound.
4. Make one sound playable with a key or slider, then connect it to the
   chosen movement. Keep the manual control for comparing sound and
   tracking independently. With no preferred instrument, a continuous tone
   controlled by hand position is a small starting point.
5. Let Tigger tune the movement range and response by playing. Add another
   control, a richer sound, or another instrument as their idea develops.
   Add switching between instruments only when there is a second one.

## Tips for Owl

### Implementation and sound recipes

Python with OpenCV, MediaPipe, NumPy/SciPy, and SoundCard worked in the
recorded trial; a complete browser application was not tested. Use an
existing hand-tracking model. Keep camera processing on Tigger's device.

Read [Synthesis basics](assets/synthesis-basics.md) and the recipe for the
chosen sound: [theremin](assets/theremin-synthesis.md),
[guitar](assets/guitar-synthesis.md), or [drums](assets/drum-synthesis.md).
Implement only the needed parts; reverb, multiple voices, and distortion
can follow a playable first sound. The recipes use mathematics and state
updates that can be implemented in the chosen language.

### Sound and controls

Calibrate pitch range, movement area, and thresholds to Tigger's comfortable
reach. Note names, a keyboard overlay, and semitone range shifts helped
with theremin. Keep guides aligned with the actual mapping. Smooth pitch
and amplitude changes without resetting oscillator phase.

Start at a low listening level and provide an accessible mute. Keep final
output gain separate from excitation strength and distortion drive, which
also affect timbre. Leave headroom for overlapping sounds.

Slow detection made rhythmic playing frustrating in the trial. A continuous
tone can be more forgiving than rapid hits; broad movements may track
better than precise finger gestures. Judge the chosen mechanic by playing,
not just by whether gestures are recognized. If its meaning is unclear,
a short animation can show the tracked point, trigger line, stroke, and
return movement before implementing more controls.

## Backup ideas

### Theremin

Playable in the trial. A stationary hand holds a continuous tone, though
changes still lag when tracking is slow.
One hand's screen position controls pitch; the other controls volume.
An optional keyboard overlay shows notes without snapping pitch to them.
Opening and closing a hand for volume is an untested alternative to
position control.

### Guitar

Acoustic and electric versions were playable. Around four chords selected
by a fist or extended fingers offered an alternative to continuous pitch.
The other hand crossed a visible line to strum; direction and speed shaped
the stroke. Slow crossings still played. Let Tigger choose the chords or
explore a short progression in a musical style they enjoy.

### Drums

The trial produced sounds but detection was too slow for comfortable
rhythmic playing. Try one hit before building a kit. An untested alternative
is a repeating rhythm with gestures changing accents or timbre, reducing
the need for precisely timed detection.

Further possibilities include invented instruments, harmony, echo, or
sound effects. A guitar effect needs an audio source; audition it with the
existing synthesized sound before adding microphone or instrument input.

## Troubleshooting

- **Smooth preview, delayed sound:** compare camera rate, detection rate,
  and result age. Process the latest frame without a backlog; consume each
  detection once for hit triggering.
- **Extra hits or a hit on tracking return:** rearm only after moving away
  from the trigger line. After a longer tracking loss, use the first new
  position as a reference, not a stroke.
- **Hands exchange functions:** the trial assigned roles by screen position,
  so crossing hands swapped them. Agree this behavior with Tigger or change
  the mapping; check lighting when hands disappear.
- **Clicks or jitter:** preserve oscillator state, smooth continuous controls,
  and fade starts and stops. Brief recognition stability helps chord selection.
- **Audio gaps or severe slowdowns:** measure audio generation and detection
  separately before changing buffers, backends, or concurrency. Read the
  [performance notes](assets/performance-notes.md) for the matching symptom.
