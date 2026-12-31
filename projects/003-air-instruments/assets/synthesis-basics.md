<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Synthesis notation and building blocks

These language-independent recipes condense the supplied theremin, guitar,
and percussion synthesis notes. They describe sound generation and processing;
implement only the parts needed for the chosen sound. Numerical settings are
starting points for tuning.

## Notation

| Symbol | Meaning |
| --- | --- |
| Fs | Output sample rate: 44,100 or 48,000 Hz |
| n, t | Sample index and time in seconds, t = n / Fs |
| f, phi | Frequency in Hz and phase in radians |
| p | Pitch in semitones, with p = 69 meaning 440 Hz |
| v | Excitation strength, from 0 to 1 |
| noise(), U() | Independent draws uniform on [-1, 1] and [0, 1] |
| clamp(x, a, b) | Limit x to [a, b] |
| fract(x) | x minus floor(x) |

Use floating-point samples. A repeatable random seed can reproduce a sound
variant; no particular random-number algorithm is required.

## Core recipe

Pitch conversion and continuous phase:

```text
f = 440 * 2^((p - 69) / 12)
phi <- (phi + 2*pi*f/Fs) modulo (2*pi)
```

Smooth a changing parameter q toward its target at each audio sample:

```text
k = 1 - exp(-1 / (Fs*tau))
q <- q + k*(target - q)
```

Here tau is a time constant in seconds; one tau covers about 63% of a step.
For a decaying sound use exp(-t/tau). Preserve phase, delay buffers, filter
history, and envelope time across audio blocks.

### Filters

LP(fc, Q), HP(fc, Q), and BP(fc, Q) denote low-pass, high-pass, and unit-peak
band-pass biquads. The default Q is 1/sqrt(2). Each instance has its own
initially zero history. With theta = 2*pi*fc/Fs and alpha = sin(theta)/(2*Q):

```text
A0 = 1 + alpha; A1 = -2*cos(theta); A2 = 1 - alpha
LP: (B0, B1, B2) = ((1-cos(theta))/2, 1-cos(theta), (1-cos(theta))/2)
HP: (B0, B1, B2) = ((1+cos(theta))/2, -1-cos(theta), (1+cos(theta))/2)
BP: (B0, B1, B2) = (alpha, 0, -alpha)

bi = Bi/A0; a1 = A1/A0; a2 = A2/A0
y[n] = b0*x[n] + b1*x[n-1] + b2*x[n-2] - a1*y[n-1] - a2*y[n-2]
```

Band(lo, hi) means HP(lo) followed by LP(hi). Keep cutoffs below Fs/2.
Writing LP(fc)(x) means applying that filter to signal x.

## Timbre and output controls

Envelope times, harmonic weights, filter cutoffs, and Q shape the sound.
Keep the final listening gain separate from these controls and from
distortion drive. Begin at a low output level and leave headroom when
mixing voices. Normalizing every sound to the same peak would erase
intended differences in excitation strength.

## Checks

Check for finite samples, adequate mix headroom, and continuity at block
boundaries. Rendering the same parameter sequence in different block sizes
should preserve the sound. Use short fades for starts, stops, or replaced
voices when abrupt changes would click.
