<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Acoustic and electric guitar synthesis

English synthesis-only adaptation of the supplied `Gitara.md`.
Filters and notation are defined in [Synthesis basics](synthesis-basics.md).

## Model and controls

Use up to six independent Karplus–Strong string voices. An acoustic body
colors their sum; an electric model adds pickups and shared distortion.

| Parameter | Acoustic | Electric |
| --- | --- | --- |
| f: string frequency | 70–1400 Hz | 70–1400 Hz |
| v: excitation strength | 0–1 | 0–1 |
| T60: fundamental decay time | 3.2 s | 5.5 s |
| b: loop smoothing | 0.48 | 0.23 |
| r: pluck position, fraction of string | 0.19 | 0.13 |
| Pickup position | — | 0.095 |
| Distortion drive | — | 18 |

## Core recipe

### String initialization

Compensate the loop filter's phase delay rather than rounding Fs/f:

```text
P = Fs/f; omega = 2*pi/P
R = 1 - b + b*cos(omega); I = b*sin(omega)
delta = atan2(I, R)/omega
N = floor(P - delta - 0.5)
d = P - delta - N
q = tan(omega*d/2)/tan(omega/2)
c = (1 - q)/(1 + q)
gain = min(0.99999, 10^(-3/(f*T60))/sqrt(R^2 + I^2))
```

Fill an N-sample ring buffer with an excitation shaped by pluck position:

```text
k = round(r*N)
B[j] = noise[j] - noise[(j-k) modulo N]
B <- B * (0.16*v / max(1e-12, max(abs(B))))
```

Here noise is a freshly generated N-sample noise array. Set the ring index
to zero, x_prev = B[N-1], and l_prev = z_prev = 0.

### String update

For each output sample and each active string, read and replace one cell:

```text
x = B[index]
l = (1 - b)*x + b*x_prev
z = c*l + l_prev - c*z_prev
B[index] = gain*z
x_prev <- x; l_prev <- l; z_prev <- z
index <- (index + 1) modulo N
```

The string output is x. Each voice retains its own buffer and history.
The all-pass coefficient c supplies the remaining fractional delay d.

### Acoustic body

Sum string outputs, then apply independent filters:

```text
s = HP(65)(sum(strings))
body = s + 0.75*BP(105, 4)(s) + 0.55*BP(205, 5)(s)
         + 0.28*BP(410, 3)(s)
output = 0.75*LP(9000)(body)
```

### Electric pickup, amplifier, and cabinet

For each string use x[n] - x[n-D], where D = max(1, round(0.095*P)) and
the pickup delay starts with zeros. Sum pickups before distortion:

```text
s = HP(95)(sum(pickups))
u = s + 0.65*BP(1100, 0.8)(s)
```

Upsample u by four, low-pass the interpolated signal, apply tanh(drive*u),
low-pass again, and decimate by four. A reference resampler inserts zeros
with gain four and uses separate 97-tap, unity-DC-gain Blackman-windowed
sinc filters, each cutting off at 0.40*Fs while operating at 4*Fs.
This limits aliasing from distortion; retain all resampler state.

For the downsampled signal w:

```text
cabinet = w + 0.35*BP(125, 1.5)(w)
output = 0.38*LP(4800)_2(LP(4800)_1(cabinet))
```

The two low-pass stages have separate histories. Apply final listening gain
after this chain. Shared distortion lets simultaneous strings interact.

## Timbre options

- Change T60 for sustain; the gain cap may shorten high-note decay.
- Move the pluck position toward the center or b toward 0.5 for a darker
  sound. Pluck position shapes excitation; b shapes subsequent decay.
- Change pickup position or body/cabinet resonances for another color.
- Try drive 5–9 for gentler saturation or 24–32 for stronger distortion.
  Adjust listening gain afterward to compare colors at similar loudness.
- Independently excite several voices, optionally staggered by a few
  milliseconds, to vary the attack of a chord.

## Checks

At 110 Hz and Fs = 44,100, the fundamental period should be about 400.91
samples after the attack; the largest spectral peak may be a harmonic.
Check decay, finite samples, and mix peaks. Reduce output gain if needed
rather than clipping individual strings. This is a simplified model,
without coupled strings or measured instrument/cabinet responses.
