<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

## First visible result

1. Get a full-screen, full-color live camera preview working with one face.
   Keep an obvious way to leave full-screen mode or close the application.
2. Add an existing face-landmark model and show the tracked eyes, mouth,
   and face outline.
3. Add one effect chosen by Tigger. A simple overlay counts as a complete
   first effect.
4. Add an original/filter toggle and an effect-strength control.

## Tips for Owl

Choose the stack around Tigger's intended use: a local application or something
shareable through a browser. The reference prototype used Python, OpenCV, and
MediaPipe. Use an existing landmark model; training one is unnecessary initially.
Keep camera frames local by default. Start with one face and one effect.

Use observations such as "too round" or "leave the mouth higher" to adjust
individual regions. When words are not enough, invite a reference image
and help identify what makes it distinctive: shape, expression, color,
shadows, or highlights.

For morphing, consider shading alongside geometry: shadows and highlights
can help a changed shape read as intended. Judge the image with Tigger;
passing technical checks does not make an effect convincing.

Explain when useful that the model locates facial features while graphics
code moves or colors pixels.

When combining effects, apply makeup before morphing so it moves with the
features; draw ears afterward to preserve their shape. Face geometry can
be fussy; eyeliner is less argumentative.

## Backup plan

- Drag makeup: begin with lipstick inside the outer lip contour, excluding
  the mouth opening and teeth. Add colorful eyeshadow above the upper eyelids,
  leaving the eyes clear, then blush on the cheeks. Use softly edged masks
  and blend colors with the camera image to retain its texture and lighting.
- Cat: begin with a small nose over the tracked nose tip and whiskers on
  either side. Then add triangular ears above the forehead. Scale the shapes
  with face width and rotate them with the line between the eyes so they
  follow head movement. Draw the shapes directly; no image assets are needed.

## Troubleshooting

- If the camera does not open, check available video devices, alternative camera
  indices, permissions, and whether another application is using it. One failed
  attempt does not establish that no camera exists. Use short, targeted checks
  and report what was actually checked.
- If the preview is unexpectedly monochrome, inspect frame capture and color
  conversions. Keep the display image in color; any grayscale processing
  should use a separate copy. In OpenCV, check BGR/RGB conversion when passing
  frames between capture, the model, and display.
- Start with one tracked face; allow group use with a configurable limit of
  up to four faces. The reference laptop struggled with two, so four is a cap,
  not a performance promise. If the preview slows down, reduce processing
  resolution or simplify the effect, then reduce tracked faces if needed.
  Let Tigger judge responsiveness.
- If camera or tracking failures appear after a change, return to a working
  preview and landmark overlay. Disable makeup and deformation while isolating
  the failure, then add the effect back incrementally.
