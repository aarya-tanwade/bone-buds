# OSSIS / Documentation

Engineering records for OSSIS, the first BoneBuds prototype.

This directory contains our hardware setup, verified test results, development history and technical documentation.

## Current project status

We have verified Bluetooth A2DP playback, wireless OTA updates, independent left/right stereo playback, our V1 3D-printed mono wearable, and a custom etched single-layer stereo PCB (T04).

The Prototype 1 hardware uses an ESP32-WROOM-32, two MAX98357A amplifiers and two separate bone-conduction transducers.

The stereo DSP firmware lives in `main.ino`, with `T04_pcb_stereo.ino` mapping `PIN_DOUT` to `GPIO 27` for the custom PCB. Wireless OTA remains available in the preserved T02 firmware and is not yet integrated into the stereo build.

## Documentation index

| Document | Purpose |
| --- | --- |
| [Bench & PCB setup](test-setup.md) | Dual-amplifier stereo wiring, PCB pinouts, SD_MODE configuration and hardware connections |
| [Test results](test-results.md) | Verified milestones, observations, fault isolation and supporting evidence |
| [Development log](development-log.md) | Chronological engineering progress, earlier experiments and Prototype 1 completion work |
| [Firmware guide](../code/README.md) | Firmware architecture, required libraries and upload instructions |
| [CAD & 3D printing guide](../cad/README.md) | Wearable headset, pocket enclosure STLs and mechanical specifications |

## Verified test records

| Test / Milestone | Description | Status |
| --- | --- | --- |
| [T01: Bluetooth A2DP](../code/ossis/tests/T01_wroom_bt_a2dp/README.md) | Initial Bluetooth playback through one MAX98357A | **PASSED** · 24 Oct 2026 |
| [T02: Wireless OTA](../code/ossis/tests/T02_mono_ota/README.md) | Wireless firmware uploads using ArduinoOTA | **PASSED** · 29 Oct 2026 |
| [T03: Independent Stereo](../code/ossis/tests/T03_independent_stereo/README.md) | Independent left/right playback using two amplifiers and two BCTs | **PASSED** · 7 Nov 2026 |
| [OSSIS V1 Wearable](../images/ossis_v1/ossis_v1.jpg) | First 3D-printed mono wearable headset ([demo video](https://youtu.be/oZbUPhnJGl8)) | **PASSED** · 18 Nov 2026 |
| [T04: Custom Stereo PCB](../code/ossis/tests/T04_pcb_stereo/T04_pcb_stereo.ino) | In-house etched single-layer stereo PCB (`GPIO 26 / 25 / 27`) | **PASSED (PCB)** · 28 Dec 2026 |

## Development progression

```mermaid
flowchart LR
    t01["T01<br/>Bluetooth playback<br/>24 Oct"]
    t02["T02<br/>Wireless OTA<br/>29 Oct"]
    t03["T03<br/>Independent stereo<br/>7 Nov"]
    v1["OSSIS V1<br/>Mono wearable<br/>18 Nov"]
    t04["T04<br/>Custom stereo PCB<br/>28 Dec"]
    next["V2 TPU headset,<br/>pocket casing &<br/>battery integration"]

    t01 --> t02
    t02 --> t03
    t03 --> v1
    v1 --> t04
    t04 --> next

    classDef done fill:#eaf3ec,stroke:#7b9e83,color:#23442a
    classDef next fill:#edf2f7,stroke:#7896ad,color:#253d50

    class t01,t02,t03,v1,t04 done
    class next next
```

## Hardware documentation

The stereo setup uses two independent amplifier paths:

- One MAX98357A selects the left audio channel and drives the left BCT.
- The second MAX98357A selects the right audio channel and drives the right BCT.
- Both amplifiers share the ESP32's I²S clock and data connections (`GPIO 26 / 25 / 22` on T03 bench; `GPIO 26 / 25 / 27` on T04 custom PCB).

The [setup guide](test-setup.md) documents the connections and resistor-based SD_MODE channel selection (`1 kΩ / 230 Ω` on T03 bench; `1 kΩ / 220 Ω` on T04 PCB).

The [T03 test record](../code/ossis/tests/T03_independent_stereo/README.md) documents the bench stereo architecture, and the [PCB files](../cad/pcb/) contain the KiCad layout, BOM and 1:1 UV etching artwork for T04.

> [!NOTE]
> Older diagrams and records may show the earlier shared-amplifier mono configuration. These are retained as historical development references. Refer to the setup guide and T04 PCB files for the latest stereo hardware configuration.

## Repository references

| Resource | Location |
| --- | --- |
| Current stereo firmware | [code/ossis/main/main.ino](../code/ossis/main/main.ino) |
| T04 custom PCB firmware | [code/ossis/tests/T04_pcb_stereo/T04_pcb_stereo.ino](../code/ossis/tests/T04_pcb_stereo/T04_pcb_stereo.ino) |
| Firmware directory | [code/](../code/README.md) |
| Custom PCB files (KiCad & UV PDF) | [cad/pcb/](../cad/pcb/) |
| V2 3D-printed headset & casing STLs | [cad/ossis_v2_stl/OSSIS_print_files/](../cad/ossis_v2_stl/OSSIS_print_files/) |
| Hardware diagrams | [images/diagrams/](../images/diagrams/) |
| Component references | [images/components/](../images/components/) |
| T02 test evidence | [images/tests/T02/](../images/tests/T02/) |
| T03 hardware evidence | [images/tests/T03/](../images/tests/T03/) |
| OSSIS V1 wearable photo | [images/ossis_v1/](../images/ossis_v1/) |
| OSSIS V2 PCB photos | [images/ossis_v2/](../images/ossis_v2/) |

## Prototype naming

Our initial baseline records used the name Alpha 0.1. The first developed BoneBuds prototype is now called **OSSIS**.

OSSIS documents Prototype 1 across its bench, V1 mono wearable, and V2 custom-PCB stereo iterations. Subsequent wearable, battery-powered and enclosure refinements are recorded as milestones within this prototype track.