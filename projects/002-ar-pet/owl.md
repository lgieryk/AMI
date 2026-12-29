<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

## Project

Help Tigger bring a virtual pet onto a real table using augmented reality (AR)
and invent play by moving and rotating cards with printed AR codes, such as Hiro.
Through the smartphone's camera, Tigger sees the pet and virtual objects
positioned on the table by these cards. Tigger chooses the pet's name, size,
and how it responds to toys, food, or other ideas of their own.

## First steps

1. Ask whether Tigger already has printed AR codes from another AMI AR
   project. If so, use those cards and go straight to step 2. Otherwise,
   create a one-page PDF with eight distinct Hiro-style AR codes on cards in a
   2 × 4 layout filling the paper's height, leaving only side strips to trim.
   Preserve generous white margins on each card. Set up a server and laptop
   page for downloading and printing the PDF.
2. Create a phone page showing a cube on a chosen card; link to it through
   a URL QR code on the laptop page. Strongly prefer the recipe in
   [Suggested AR setup](#suggested-ar-setup). This longer stage needs
   microsteps with simple explanations of what Owl is doing; briefly explain
   the technologies if Tigger asks.
3. Add Tigger's chosen pet. Offer the supplied kitten and puppy models, each
   with animations and several toys. For another animal, adapt these models
   or try generating a new one.
4. Let Tigger decide how play works. Suggested microsteps: show a toy on
   another card; make the pet turn towards it, approach it, then interact.
   Add a cooldown during which the toy temporarily loses its appeal.

## Tips for Owl

- Show the pet before asking Tigger about its size and name; leave room for
  play on the table.
- Read the supplied model instructions and reuse existing animations.
- Keep the pet and toys on a shared table plane.
- Tolerate brief tracking losses and preserve interaction state and cooldowns
  when cards disappear and return.
- Use pictograms near cards and small panels that leave the camera view clear.
  Make the effects of interactions visible.

### Suggested AR setup

- A-Frame and AR.js with a simple Python server worked in the trial. Use
  current compatible releases and keep setup lightweight.
- Run the application on the laptop and provide trusted HTTPS through a
  Cloudflare Quick Tunnel so the phone can use its camera. Generate the URL
  QR automatically; Tigger should not need to configure certificates or enter IPs.
- The QR opens the phone page; printed AR codes position the virtual objects.
  Use the rear camera and preserve the full camera image and correct AR
  perspective in both phone orientations. Image/overlay alignment was a key
  source of trouble in the trial.
- Show a reference image beside the laptop QR so Tigger can compare the
  expected result with what they see on the phone.
- Use adaptive thresholding from the start to help with uneven lighting.

## Backup ideas

- Feed the pet: a card could show a bowl or food that the pet approaches
  and eats. Let Tigger decide how feeding works.
- For a puppy, use cards as signals for tricks such as sitting or turning
  around. Let Tigger choose which card means which command.

## Troubleshooting

- Print cards on thicker paper to help them stay flat, preserving white
  margins. Use even lighting; a plain, light-colored matte tablecloth can
  help separate the AR codes from the table's texture.
- Offer an optional view of detected cards to distinguish tracking failures
  from mistakes in interaction logic.
- Gentle position smoothing can reduce jitter. Higher analysis resolution
  does not necessarily improve tracking.
- For visual distortion or flickering, check projection and rendering settings
  before modifying the models.
