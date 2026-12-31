<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Theremin synthesis

English synthesis-only adaptation of the supplied `Theremin.md`.
Notation and smoothing are defined in [Synthesis basics](synthesis-basics.md).

## Model and controls

A continuous oscillator with four harmonics, amplitude-dependent color,
vibrato, and optional stereo reverb.

| Control | Starting value or range |
| --- | --- |
| p: pitch | 45–93 semitones; 69 = 440 Hz |
| a: internal amplitude | 0–1 |
| z: vibrato development | 0–1 |
| g: final listening gain | 0.22 |
| w: reverb mix | 0.19 |

## Core recipe

Smooth p, a, and z using time constants 0.025, 0.015, and 0.060 seconds.
At each sample, with t measured from oscillator creation:

```text
mod = sin(2*pi*5.48*t + 0.34*sin(9*t))
m = p + (0.034 + 0.126*z)*mod
f = 440 * 2^((m - 69)/12)
phi <- (phi + 2*pi*f/Fs) modulo (2*pi)
x = a * (sin(phi) + 0.19*a*sin(2*phi + 0.35)
         + 0.074*sin(3*phi) + 0.024*sin(4*phi + 0.6))
```

Keep phi continuous during pitch changes and silence. The second harmonic
has amplitude 0.19*a^2, so quieter excitation also produces a softer color.
Set listening loudness with g after synthesis and effects.

## Timbre options

- Start with a*sin(phi) for a simpler tone, then add harmonics.
- Reduce 0.19 toward 0.12 for a softer second harmonic.
- Increase z gradually for more vibrato on sustained tones. Its depth ranges
  from 3.4 to 16 cents; z = 0 still leaves subtle vibrato. Set m = p to disable
  pitch modulation completely. The inner 9*t is in radians, not 9 Hz.
- Adjust smoothing to balance continuity and responsiveness.

For reverb, generate a one-second impulse h independently for each channel.
Multiply zero-mean, unit-variance Gaussian noise by:

```text
u = clamp((t - 0.022)/0.036, 0, 1)
envelope = exp(-7*t) * (0.5 - 0.5*cos(pi*u))
```

Normalize each impulse to unit energy: h <- h/sqrt(sum(h^2)). Convolve the
mono oscillator signal with each impulse and output g*(x + w*(x*h)). Keep
the reverb state when the oscillator fades so its tail can finish.

## Checks

With modulation disabled, p = 69 gives 440 Hz; adding 12 gives 880 Hz.
With a = 0.8 and no reverb, harmonics 2, 3, and 4 have amplitudes 15.2%,
7.4%, and 2.4% of the fundamental. Pitch or amplitude updates should not
reset the oscillator or create clicks.
