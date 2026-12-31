<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Performance and tracking notes

The recorded trial used Python with OpenCV, MediaPipe, NumPy/SciPy,
and SoundCard on a Dell Latitude 7420 running Linux. A complete browser
application was not tested. These observations do not establish setup time
or responsiveness on another computer.

Drums could be triggered from the keyboard, and the theremin source example
included sliders, allowing sound checks independently of tracking. Several
implementation steps kept the conversation waiting too long; a working
demo alone did not establish satisfactory session pacing.

## Smooth preview but delayed playing

Measure camera FPS, detection frequency, and the age of detection results
separately. A responsive preview can still be paired with stale hand
positions. In the trial, separating detection from the preview and audio
helped keep them responsive. The camera and audio had their own threads,
and detection ran in a separate process. Keep only the latest waiting
frame instead of accumulating a backlog, and reject results too old
to represent Tigger's current movement.

## Intermittent severe slowdowns

Check the power profile, CPU clocks during a slowdown, and temperatures.
On the trial's Dell Latitude 7420, all CPU threads sometimes dropped to
around 400 MHz even with the performance profile enabled. Detection then
took roughly 170–295 ms instead of around 16–25 ms. Moving detection into
another process and changing OpenCV's thread count did not remove this
system-level limitation.

The performance profile helped. On a suitable Linux system, check whether
thermald is available and active; missing system packages may require
administrator help. A later short comparison after its installation ran
well, but the precise cause of throttling and thermald's independent
effect were not established. Keep thermal protections enabled and verify
any improvement through several minutes of representative playing.

## Missing hands or confusing left and right

Check lighting and whether both hands are clearly visible. Better light
helped detection in the trial. Agree what left and right mean in a mirrored
preview. The trial assigned functions by screen position rather than the
detector's handedness labels. This made the controls clearer, but crossing
the hands then exchanged their roles. Make that behavior explicit or agree
another mapping with Tigger.

## Repeated hits or missed slow strokes

Use each new detection result only once for event triggering. Reject stale
results and separate detecting a stroke from measuring its strength.
For guitar, crossing a trigger line caused the strum, while movement speed
controlled dynamics; slow crossings were still allowed to play. A stable
tracked hand point, a small distance to move away before rearming, and
a short repeat guard helped prevent jitter from causing extra hits.

## Tracking loss interrupts playing or triggers a sound on return

Choose a brief tracking-loss tolerance suited to the instrument. In the
trial, guitar retained the chord through a short loss of the selecting
hand, then cleared the selection and muted after a longer absence.
Require stable recognition again when appropriate. For movement-triggered
sounds, treat the first position after a longer loss as a new reference
rather than a stroke. Balance continuity against delayed response to
intentional hand removal.

## Audio breaks up during rapid playing

Measure synthesis time separately from the intervals between audio blocks
and from tracking interruptions that intentionally mute the instrument.
A long audio interval indicates a risk of interruption; it does not by
itself prove a device-buffer underrun. Generate audio in small blocks with
processing headroom, preserve synthesis state between blocks, and limit
simultaneous voices. The trial also gently faded replaced voices.

Replacing live guitar synthesis with prepared samples reduced generation
cost but did not remove the pauses. Samples also required preparation,
memory, and disk space. Confirm that synthesis is the bottleneck before
rebuilding the sound engine or increasing buffers, which can add latency.

## Pitch or volume jitters, or parameter changes click

Smooth continuous control values at audio rate and preserve oscillator
phase between updates. Use short amplitude ramps for starts and stops.
The theremin recipe uses 25 ms pitch smoothing and 15 ms amplitude
smoothing as starting points. Adjust these by listening: stronger
smoothing can hide jitter while adding an unwelcome delay. For discrete
chord gestures, use brief recognition stability rather than treating
every transient hand shape as a new choice.

## Controls feel cramped or the note guide is misleading

Check the comfortable movement area and the mapping to pitch or other
parameters. Reduce or shift the active range if needed. In the trial,
semitone shifts were more useful than octave jumps for adjusting theremin's
range. Regenerate note guides when the range changes and check that their
orientation agrees with both the displayed movement and the sound.

## Changing loudness unexpectedly changes the sound's character

Check where gain is applied. Theremin's internal amplitude also controls
its harmonic balance, and changing a signal before distortion changes
the amount of saturation. To change listening loudness while retaining
the chosen color, adjust final gain after synthesis and effects. Compare
settings at similar listening levels, and control peaks across the whole
mix rather than clipping individual voices.

## GPU is faster on average but playing remains uneven

Compare CPU and GPU using the same frames, resolution, settings, and
hardware, including cases with two hands. Check p95/p99 latency, maxima,
and detection quality alongside the median. In the trial, GPU had a faster
median, but CPU had more stable latency with two hands and was retained.
Avoid comparing unrelated workloads or running heavy tests during the
measurement. A short good run does not establish reliable playing.

## An audio dependency blocks startup

Check which audio backend and system libraries are actually available.
In the Linux trial, missing PortAudio blocked the planned sounddevice
backend; SoundCard worked with the available PulseAudio/PipeWire setup.
Consider a compatible alternative before spending the session installing
system dependencies. This was a verified route on the trial machine,
not a backend requirement for every platform.

## A pause on first detection or periodic garbage-collection stalls

If measurement points to process communication, inspect what is being
transferred. Sending MediaPipe objects caused imports during deserialization
in the preview process and a first-detection pause of around 0.8 seconds.
Sending plain coordinate data avoided that source of delay.

Garbage-collection pauses also affected audio. A separate detection process
helped isolate its pauses. The Python trial initialized the window and
audio backend before freezing the existing object graph with gc.freeze().
New objects remained subject to collection, and the freeze was undone
at shutdown. Consider this implementation-specific technique only after
confirming GC's contribution through measurement.
