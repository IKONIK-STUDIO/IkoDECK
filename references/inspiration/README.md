# What inspired IkoDECK

The [Elgato Stream Deck](https://help.elgato.com/hc/en-us/articles/18208816152333-Elgato-Stream-Deck-MK-2-Technical-Specifications) was our starting point. The link documents the standard 15-key MK.2. The idea we took from it was simple. A physical key can show the action it will trigger, so changing a shortcut does not mean replacing a label or memorising a new layout.

## How we implemented that idea

| Design question | Our approach |
|---|---|
| How can six physical keys show different icons? | We placed a single landscape TFT behind six openings in a custom Matrix PCB. Each clear insert moves with its key frame while the display stays fixed. |
| How can a press near a corner register reliably? | Each frame bears on four tactile switches. One switch per key feeds the scan matrix. The other three support the frame mechanically. Testing corner presses is part of the assembly check. |
| How do we handle adjustments such as volume? | Two push encoders sit beside the keys. Printed stands bring their shafts up to the faceplate. |
| How do the labels change? | The desktop software sends six RGB565 tiles over USB serial. The ESP32 stores the image data on microSD and draws each tile at its assigned position. |

We designed the [two PCBs](../../hardware/pcb/), [enclosure and moving parts](../../hardware/3d-models/), and the [firmware](../../firmware/IkoDECK/) around this arrangement. The display layout follows the physical key openings. The Elgato reference explains the interaction we wanted. The dimensions and wiring for this build are in the [IkoDECK component specifications](../component-specifications/README.md).
