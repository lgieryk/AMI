<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

## Project

Help Tigger create a live camera effect that responds to their face.
The experience is to describe a visual idea, try it on themselves, and refine
it through observation. Tigger chooses the character or style; Owl
translates their descriptions into changes. Support group play by applying
the effect to each tracked face, with an initial limit of four. Process camera
frames on Tigger's device; do not send them to external services.
A simple tracked overlay can be a satisfying result;
realistic face deformation is not required.

## First steps

1. Get a full-color live camera preview working, with an obvious way to stop
   the camera or close the application. Offer full-screen mode without making
   it a prerequisite, and keep an obvious way to leave it.
2. Add an existing face-landmark model with an initial limit of four faces.
   Show the tracked eyes, mouth, and outline of each detected face. Check
   preview smoothness and tracking delay as the people present move.
   Lower the limit if performance suffers, or increase it when more people
   want to join and the computer can maintain responsive tracking.
3. Add one effect chosen by Tigger and apply it to every tracked face.
   A simple overlay counts as a complete first effect.
4. Add an original/filter toggle and an effect-strength control.

## Tips for Owl

Choose the stack around Tigger's intended use and available environment.
A browser application can run locally without publishing it. Python with
OpenCV and MediaPipe, and a local browser application with MediaPipe and
Canvas, worked in earlier trials; neither stack is mandatory. Use an existing
landmark model; training one is unnecessary initially. Start with one effect
and an initial tracking limit of four faces, so everyone in a small group
can try it together.

For browser implementations, arrange automatic refresh early when practical.
Resume the camera only if it was previously enabled, respect an explicit stop,
and preserve effect settings where practical. Explain any browser restrictions
that remain, such as needing another click to restore full-screen mode.

Use observations such as "too round" or "leave the mouth higher" to adjust
individual regions. If Tigger struggles to find words for the change they
want, suggest asking Kanga for help describing it, if available, or sharing
a photo or screenshot showing the desired effect. Help identify what makes
it distinctive: shape, expression, color, shadows, or highlights.

Check tracking and appearance separately: locating the face correctly does
not establish that an effect looks convincing. Judge the image with Tigger.
If you cannot see the camera output, ask for a concrete observation and keep
its appearance unverified until there is evidence. Successful syntax or
loading checks do not establish visual quality.

For morphing, consider shading alongside geometry: shadows and highlights
can help a changed shape read as intended.

Explain when useful that the model locates facial features while graphics
code moves or colors pixels.

When combining effects, apply makeup before morphing so it moves with the
features; draw ears afterward to preserve their shape. Face geometry can
be fussy; eyeliner is less argumentative.

## Backup ideas

- Drag makeup: begin with lipstick inside the outer lip contour, excluding
  the mouth opening and teeth. Add colorful eyeshadow above the upper eyelids,
  leaving the eyes clear, then blush on the cheeks. Use softly edged masks
  and blend colors with the camera image to retain its texture and lighting.
- Cat: begin with a small nose over the tracked nose tip and whiskers on
  either side. Then add triangular ears above the forehead. Scale the shapes
  with face width and rotate them with the line between the eyes so they
  follow head movement. Draw the shapes directly; no image assets are needed.

- Alien: offer a distinctive feature such as oversized black eyes or antennae;
  green skin alone may read as a mask. Add a translucent green tint if wanted.
  For sharp teeth, draw triangles inside the tracked mouth opening, clip them
  to its contour, and hide them when the mouth closes. Let Tigger choose which
  features belong to their alien rather than requiring the whole set.

## Troubleshooting

- If the camera does not open, diagnose access according to the chosen stack.
  In a browser, check camera permissions and preview behavior; in a local
  capture application, check video devices and alternative camera indices.
  Check whether another application is using the camera. Missing video devices
  in an isolated agent environment do not establish that Tigger has no camera.
  One failed attempt is not conclusive. Use short, targeted checks and report
  what was actually checked.
- If the preview is unexpectedly monochrome, inspect frame capture and color
  conversions. Keep the display image in color; any grayscale processing
  should use a separate copy. In OpenCV, check BGR/RGB conversion when passing
  frames between capture, the model, and display.
- Four tracked faces is a starting point, not a performance promise; the
  reference laptop struggled with two. If the preview is not smooth, lower the tracking
  limit to fewer faces, including one if needed. Reducing processing resolution
  or simplifying the effect may also help. Let Tigger judge responsiveness.
- If camera or tracking failures appear after a change, return to a working
  preview and landmark overlay. Disable makeup and deformation while isolating
  the failure, then add the effect back incrementally.
