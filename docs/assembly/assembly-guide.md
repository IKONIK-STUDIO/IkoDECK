# Building IkoDECK

Keep the front panel removable. Test the electronics on the bench before bonding the case. The mounting dimensions below come from the enclosure CAD. Check the printed parts, module heights and screw lengths on your own build before tightening anything.

## 1. Check the parts and tools

Use the [BOM](../../BOM/BOM.csv) for purchasing and the [wiring guide](wiring-guide.md) for pad numbers. Count the parts for one deck.

| Group | Required parts |
|---|---|
| Main | Main PCB, 30-pin DOIT ESP32 DevKit V1, 3.5-inch SPI ILI9488 TFT, separate 3.3 V microSD reader, compatible microSD card of at least 1 GB |
| Controls | 2 EC11 push encoders, 4 axial 10 kΩ resistors, optional matching knobs |
| Matrix | Matrix PCB, 24 SKRKAHE020 switches, 6 1N4148WS diodes in SOD-323 |
| Cabling | 28 AWG insulated wire, 10 cm USB-C data extension with angled plug and female socket, headers or sockets as needed for the measured stack |
| Enclosure | 1 each of `front_panel`, `side_panel_left`, `side_panel_right`, `side_2`, `side_3`, `side_4` and `side_5` |
| Moving parts | 2 × `rotary_stand`, 6 × `button_cap`, 6 separate transparent inserts, nominally 20 × 20 × 4 mm, in acrylic or clear resin |
| Fasteners | 4 pairs of spacers (nominal 3 and 5 mm), 4 × M3 × 18 mm for H1–H4, 2 × M3 × 5 mm for H5–H6 and 4 × M2 × 3 mm for the front. Check lengths in step 2. |

Prepare a fine-tip soldering iron, solder, flux, tweezers, cutters, wire strippers, a multimeter, calipers, matching drivers, taps, clamps and adhesive compatible with the printed material and clear inserts. Test the adhesive on scrap for clouding.

For [printed parts](../../hardware/3d-models/), use millimetres and 100% scale. Start with PLA, 0.20 mm layers and three walls for the shell. Try 0.12 mm layers for a single cap first. These are starting settings. Remove support residue from the guides and screw seats. Check all four actuator tips and test one insert in one opening before printing the full set. Do not print the complete assembly as one part.

## 2. Dry-fit the enclosure and fasteners

Seat the four cross panels between the left and right sides. Fit `side_2` at the top, `side_3` just behind it, `side_4` at the rear with the USB opening, and `side_5` at the base. Leave the sides unglued.

Looking at the front, measure hole centres in mm from the **outer top-left corner of the front panel**, rightwards and downwards.

| Hole | X | Y | Support | Boards retained |
|---|---:|---:|---|---|
| H1 | 11.00 | 11.42 | Left side | Matrix, TFT, Main |
| H2 | 103.00 | 11.42 | Top, side_2 | Matrix, TFT, Main |
| H3 | 11.00 | 60.92 | Left side | Matrix, TFT, Main |
| H4 | 103.00 | 60.92 | Base, side_5 | Matrix, TFT, Main |
| H5 | 154.00 | 11.42 | Right side | Main only |
| H6 | 154.00 | 60.92 | Right side | Main only |

Prepare the threads before installing electronics. The six bosses have nominal Ø2.5 mm pilots, 7 mm deep, for M3 × 0.5. The four front corner pilots are Ø1.6 mm for M2 × 0.4. Remove all chips.

**Check these three fits before ordering or cutting screws.**

- **H1–H4.** Main and Matrix have Ø3.2 mm holes. Check that the actual TFT mounting holes also pass an M3 screw freely. Use smooth through-spacers for a shared bolt. The threaded brass parts listed in the BOM are price references only. Do not drill the TFT or force a screw through it.
- **H1–H4 screw length.** Use four M3 × 18 mm screws with their heads seated directly on Matrix. Both depths are measured from the outside of the front panel. The Main rear is 21.7 mm deep and the Matrix front is 8.3 mm deep. The screw crosses 21.7 − 8.3 = 13.4 mm, leaving 18 − 13.4 = **4.6 mm** in the support. Check the actual stack, usable thread depth and cap clearance before tightening.
- **H5–H6 and front.** M3 × 5 through the 1.6 mm Main leaves 3.4 mm engagement. M2 × 3 through the 2 mm face leaves only 1 mm. Verify retention and available depth before selecting longer screws. If the front and support threads bind, use a clearance hole in the removable panel only (typically Ø2.2 mm for M2). Keep the support threaded.

## 3. Populate both PCBs

Disconnect USB. Work from the lowest components upwards.

1. On Matrix, solder D1–D6 with each cathode band at pad 1. Fit all 24 switches on the front. Tack one pad, check that the body sits flat, then solder the other. Only SW1–SW6 carry signals.
2. On Main, fit the four 10 kΩ resistors. Dry-fit the ESP32 and reader on the rear, with the ESP32 USB pointing left as viewed from the front. Check both row ends and solder both ground pins. Keep joints low where the TFT will sit.
3. Fit the TFT connection at J3 on the front and the reader at J4 on the rear. Check the VCC ends against the wiring table. Use sockets only if their installed height fits. Insert the microSD card into the separate reader while power is off.
4. Align the two rotary stands over Main SW1 and SW2 using the loose front panel as a jig. Pre-wire the encoders where the stands would block access. Bond the stands to clear areas of Main, secure the encoder bodies and solder the five leads per encoder. Keep adhesive off the shafts, push mechanisms, pads and screw seats. Remove the jig and allow the adhesive to cure.

## 4. Stack the boards and connect the Matrix

From the back towards the user, fit **Main → lower spacers → TFT facing forward → upper spacers → Matrix with switches facing forward**. Align H1–H4 and centre all six windows over the display.

The CAD leaves 10.2 mm between the facing surfaces of Main and Matrix. The 3 and 5 mm spacers together leave 2.2 mm for the TFT board at its mounting points. Measure the actual board, header and rear components. Adjust the spacer pair if needed. Support the PCB around the holes and keep all load off the glass. Check that metal spacers cannot touch pads or solder joints.

With the stack temporarily aligned, cut five wires to reach Main J5 from Matrix J1 without tension. Leave a small service loop. Solder pads 1–5 one-to-one using the [pin table](wiring-guide.md#main-j5-to-matrix-j1). If a pad will be hidden, separate the boards and solder that end first. Route the bundle away from the screen, screws and moving parts.

## 5. Test before gluing

With USB unplugged, check for bridges, verify the five wires individually and check both grounds. Investigate any sustained short between supply and ground. Place the stack on an insulating surface.

Connect USB directly to the ESP32. Load the [firmware](../../firmware/IkoDECK/) and check startup at 115200 baud. Complete the handshake, press all six active switches, turn and press both encoders and transfer six distinct images. Restart and check that all six images return in the right positions. Repeat through the loose USB extension. Resolve any [faults](troubleshooting.md) before closing the case.

## 6. Install the rear USB socket and close the shell

1. Unplug power. Test-fit the **female** USB-C socket in the lower centre of the rear panel, `side_4`. The CAD opening is 11 × 5 mm with R2 corners. Check that an external plug seats fully.
2. Bond the socket housing to the inside of the panel. Keep adhesive out of the port. Support the cable near the socket, allow the bond to cure and plug the angled male end into the ESP32. Leave the ESP32 plug removable.
3. Rehearse inserting the stack through the open front. If a side blocks access, position the stack before bonding that final side. Keep the ribbon clear of screw bosses and sharp folds.
4. Glue the shell joints and locating tabs. Keep the front panel, screw holes and PCBs free of glue. Hold the shell square until cured.
5. Seat Main on all six supports. Start the four M3 × 18 mm screws at H1–H4 through the stack and the two M3 × 5 mm screws at H5–H6 through Main only. Tighten gradually in diagonal pairs. Stop if a board bows, the glass takes pressure or a screw bottoms out.

## 7. Fit the caps and removable front

Bond one 4 mm thick transparent insert to the ledge of each cap. Keep the viewing area clear. Let the adhesive cure away from the switches. Lay the deck face-up and align the four offset feet of each cap with its four switch plungers. Leave the caps free to move.

Lower the front panel over the inserts and shafts. A centred 20 mm insert in a 20.8 mm opening has 0.4 mm clearance per side. Test each key before and after tightening the four M2 corner screws evenly. Fit optional knobs last, leaving enough room for the encoder push action.

**Final check:** connect through the rear port, verify six independent keys, six correct images, both rotation directions and both push actions. No key should stay pressed when released.
