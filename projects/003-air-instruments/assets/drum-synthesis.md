<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Drum synthesis

English synthesis-only adaptation of the supplied `Perkusja.md`.
Filters and notation are defined in [Synthesis basics](synthesis-basics.md).

## Model and controls

Combine decaying oscillators, filtered noise, and resonances to generate
individual hits. Controls are instrument, strength v in [0, 1], random
seed, and open/closed hi-hat. Suggested buffer lengths:

| Instrument | Length |
| --- | --- |
| Kick | 0.45 s |
| Snare | 0.22 s |
| High / low tom | 0.52 / 0.74 s |
| Closed / open hi-hat | 0.09 / 0.65 s |
| Crash | 2.5 s |

## Core recipe

For each hit, draw independent noise values for small variations:

```text
tune = 1 + 0.015*noise()
decay = (0.86 + 0.14*v)*(1 + 0.05*noise())
bright = (0.50 + 0.50*v)*(1 + 0.05*noise())
level = v^1.2*(1 + 0.04*noise())
E(tau) = exp(-t/(tau*decay))
Phi(f, df, T) = 2*pi*tune*(f*t + df*T*(1 - exp(-t/T)))
C = Band(3000, 8000)(noise())
```

Each noise/filter stream has independent state. Phi integrates a falling
frequency; inserting the instantaneous frequency into sin(2*pi*f(t)*t)
would produce a different sweep.

### Kick and snare

```text
kick = 0.80*tanh(1.35*(sin(Phi(48, 112, 0.025))*E(0.12)
                      + 0.32*bright*C*E(0.0014)))

snare = 0.30*sin(Phi(185, 26, 0.014))*E(0.045)
      + 0.15*sin(Phi(330, 32, 0.012))*E(0.027)
      + 0.50*bright*Band(1000, 10000)(noise())*E(0.058)
      + 0.05*bright*C*E(0.002)
```

### Toms

Use five modes with frequencies [165, 263, 352, 379, 438] Hz for the high
tom or [95, 152, 203, 218, 252] Hz for the low tom. Mode amplitudes are
[1, 0.45, 0.25, 0.15, 0.08]; multiply all except the first by bright.
Decay multipliers are [1, 0.72, 0.52, 0.39, 0.28].

```text
tau0 = 0.13 for high tom, 0.185 for low tom
body = sum_k(amplitude[k] * sin(frequency[k]*Phi(1, 0.20, 0.017))
             * E(tau0*decay_multiplier[k]))
tom = 0.40*body + 0.16*bright*C*E(0.003)
```

### Hi-hat

Sum six square oscillators at [205, 304, 369, 522, 540, 800] Hz with random
initial phases. For phase p in [0, 1) and step d = f/Fs, use PolyBLEP:

```text
blep(p, d) = -(p/d - 1)^2                 if p < d
             ((p - 1)/d + 1)^2           if p > 1 - d
             0                          otherwise
square(p, d) = (1 if p < 0.5 else -1)
               + blep(p, d) - blep(fract(p + 0.5), d)
p <- fract(p + d) after each sample

metal = Band(6000, 16000)(0.32*sum(squares) + 0.36*bright*noise())
tau = 0.021 when closed, 0.15 when open
hat = 0.65*metal*(0.65*E(tau) + 0.35*E(0.004))
```

### Crash

For k = 0..31, independently draw each mode's parameters:

```text
f_k = 600*(14000/600)^((k + U())/32)
phi_k = 2*pi*U()
tau_k = (0.35 + 0.42*U())*decay/(1 + f_k/9000)
A_k = (0.6 + 0.4*U())*(bright if f_k > 4000 else 1)
ring = sum_k(A_k*sin(2*pi*f_k*t + phi_k)*exp(-t/tau_k))
crash = 0.042*ring*(1 + 0.045*sin(2*pi*4.3*t))
      + 0.33*bright*Band(3500, 15500)(noise())*E(0.46)
      + 0.24*bright*C*E(0.003)
```

### Output envelope and mix

For a buffer of N samples, multiply the selected instrument signal by level
and a short start/end envelope:

```text
attack = clamp(t/0.00035, 0, 1)
u = clamp((N - 1 - n)/(Fs*0.008), 0, 1)
output[n] = level*signal[n]*attack*u^2*(3 - 2*u)
```

For a prepared buffer, attenuate only if its peak exceeds 0.95. Do not
normalize quiet hits upward. For live block synthesis, retain oscillator,
filter, and envelope state; use conservative gain or a limiter instead
of relying on a future full-buffer peak. Leave headroom for overlapping
hits. Closing the hi-hat can fade its existing open voice over 10–20 ms.

## Timbre options

- More audible kick on small speakers: change 48 Hz to 62 and its 112 Hz
  sweep to 98, keeping the initial frequency at 160 Hz.
- Shorter snare: reduce the noise decay from 0.058 to 0.035 s.
- Softer cymbals: lower their noise/metal upper cutoff toward 12 kHz.
- Deeper toms: multiply all mode frequencies by 0.9.
- Less tonal crash: change its ring gain from 0.042 to 0.030 and wash-noise
  gain from 0.33 to 0.40.
- Vary seeds for subtle differences; optionally prepare several variants
  and strength layers ahead of playback.

## Checks

Zero strength gives silence. Buffered hits start and end at zero, contain
finite samples, and retain increasing energy with increasing strength.
Check the whole mix for clipping and verify continuity across blocks.
