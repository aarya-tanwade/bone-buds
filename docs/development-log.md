# OSSIS development log

A chronological record of our hardware experiments, firmware milestones and prototype development.

## Development timeline

```mermaid
flowchart TD
    start["Initial ESP32-S3 experiments<br/>I²S, tones and microphone loopback"]

    t01["24 October 2026<br/>T01: Bluetooth A2DP playback"]
    retest["25 October 2026<br/>Single-BCT playback check"]
    t02["29 October 2026<br/>T02: Wireless OTA"]
    mono["29 October 2026<br/>Two BCTs on one amplifier<br/>Shared mono output"]
    t03["7 November 2026<br/>T03: Independent stereo playback<br/>PASSED"]
    v1["18 November 2026<br/>OSSIS V1: 3D-printed mono<br/>wearable prototype"]
    t04["28 December 2026<br/>T04: Custom single-layer stereo PCB<br/>PASSED"]
    cad["V2 3D-printed TPU headset &<br/>pocket enclosure (IN PROGRESS)"]
    battery["Battery & charging integration<br/>(IN PROGRESS)"]
    final["Final Prototype 1 validation &<br/>audio optimization (NEXT)"]

    start --> t01
    t01 --> retest
    retest --> t02
    t02 --> mono
    mono --> t03
    t03 --> v1
    v1 --> t04
    t04 --> cad
    cad --> battery
    battery --> final

    classDef completed fill:#eaf3ec,stroke:#7b9e83,color:#23442a
    classDef planned fill:#edf2f7,stroke:#7896ad,color:#253d50
    classDef initial fill:#f5f1e9,stroke:#b29b70,color:#42351e

    class t01,retest,t02,mono,t03,v1,t04 completed
    class cad,battery,final planned
    class start initial
```

## Bench history

| Date | Work | Result |
| --- | --- | --- |
| Earlier | ESP32-S3 audio experiments | We explored I²S, tones, local playback and microphone loopback. A replacement USB cable resolved connectivity issues, but end-to-end playback remained exploratory. |
| 24 October 2026 | T01: ESP32-WROOM-32, MAX98357A and one BCT | Bluetooth A2DP playback worked. Initial noise, idle vibration and heating led us to inspect the connections. Corrected wiring produced cleaner playback. |
| 25 October 2026 | Single-BCT listening check | No unwanted idle vibration or noticeable heating during the short check. A slight audio quality issue remained. |
| 29 October 2026 | T02: Wireless OTA | Successfully uploaded firmware over Wi-Fi and returned to Bluetooth playback. |
| 29 October 2026 | Two 8 Ω BCTs on one MAX98357A | Clear and loud phone playback using two BCTs connected in parallel. Laptop streaming showed slight noise and intermittent breakup. |
| 7 November 2026 | T03: Independent stereo playback | Successfully tested two MAX98357A amplifiers with separate BCT outputs and independent left/right audio channels. |
| 18 November 2026 | OSSIS V1: 3D-printed mono wearable | Built and tested our first 3D-printed wearable bone-conduction headset in mono configuration and recorded a live playback demonstration. |
| 28 December 2026 | T04: Custom single-layer stereo PCB | Designed, etched in-house at college and soldered a dedicated stereo PCB (`BCLK = GPIO 26`, `WS = GPIO 25`, `DIN = GPIO 27`, `1 kΩ / 220 Ω` right-channel divider, `470 µF` + `0.1 µF` decoupling). Verified independent stereo output on the custom board. |

## T01: Bluetooth playback baseline

Our first verified ESP32-WROOM-32 implementation established Bluetooth Classic A2DP playback through the MAX98357A.

The initial setup exposed issues with noise, idle vibration and heating. We rechecked the physical connections and refined the audio processing configuration.

We retained the original single-amplifier firmware as the T01 reference.

[T01 test sketch](../code/ossis/tests/T01_wroom_bt_a2dp/T01_wroom_bt_a2dp.ino) · [T01 test procedure](../code/ossis/tests/T01_wroom_bt_a2dp/README.md) · [Playback demonstration](https://youtube.com/shorts/Wacn75VJihI)

## T02: Wireless OTA

We implemented wireless firmware updates using ArduinoOTA over Wi-Fi.

Bluetooth playback and OTA operate in separate firmware modes. The ESP32 saves its operating mode using Preferences and restarts when switching between them.

The update procedure allows firmware uploads through Arduino IDE without a USB data connection after the initial installation.

[T02 test sketch](../code/ossis/tests/T02_mono_ota/T02_mono_ota.ino) · [OTA procedure](../code/ossis/tests/T02_mono_ota/README.md) · [OTA demonstration](https://youtu.be/clWIIejxp3k)

## 29 October: Shared-amplifier playback

We tested two Adafruit 8 Ω, 1 W bone-conduction transducers connected in parallel to one MAX98357A amplifier.

A phone was used as the reference Bluetooth audio source.

| Observation | Result |
| --- | --- |
| Audio playback | Clear and loud |
| Transducer contact position | Just in front of each ear |
| Ambient awareness | Surrounding sounds remained audible |
| Sound leakage | No noticeable leakage at normal volume |
| Maximum volume | Not required |
| Laptop streaming | Slight noise and intermittent breakup |

This configuration demonstrated that one amplifier could drive both transducers through a shared mono output.

It was an intermediate hardware milestone, not the final stereo configuration.

## T03: Independent stereo playback

**PASSED · 7 November 2026.** We successfully implemented and tested independent left and right audio output using two MAX98357A amplifier modules.

### Hardware configuration

| Component | Quantity |
| --- | ---: |
| ESP32-WROOM-32 | 1 |
| MAX98357A | 2 |
| 8 Ω bone-conduction transducers | 2 |

Both amplifier modules receive the same I²S clock and data connections from the ESP32. Their SD_MODE pins are configured differently to select separate left and right audio channels.

Each amplifier drives its own BCT.

### Stereo signal path

```mermaid
flowchart TD
    phone["Bluetooth audio source"]
    esp["ESP32-WROOM-32"]
    dsp["Independent stereo DSP"]

    phone -->|A2DP| esp
    esp --> dsp

    dsp --> left["Left channel processing"]
    dsp --> right["Right channel processing"]

    left --> i2s["Stereo I²S output"]
    right --> i2s

    i2s --> ampL["Left MAX98357A"]
    i2s --> ampR["Right MAX98357A"]

    ampL --> bctL["Left BCT"]
    ampR --> bctR["Right BCT"]
```

### Firmware improvements

The current stereo implementation introduces:

- Independent left and right DSP instances.
- A single-pass 32-bit floating-point processing chain per channel.
- Pre-gain headroom before EQ boosts.
- A soft-knee output limiter and signed 16-bit safety clamp.
- Corrected RBJ biquad coefficient calculations for the peaking and high-shelf filters.
- ESP32 hardware APLL requested for I²S clock generation.

The configured audio format is 44.1 kHz, 16-bit stereo.

### Verification

| Check | Result |
| --- | --- |
| Bluetooth A2DP connection | **PASSED** |
| Left-only audio playback | **PASSED** |
| Right-only audio playback | **PASSED** |
| Independent stereo output | **PASSED** |
| Both amplifiers operating together | **PASSED** |
| Separate BCT outputs | **PASSED** |

The two channels were verified independently using stereo test audio.

**Hardware evidence:** [T03 stereo test photograph](../images/tests/T03/t03-stereo-hardware-setup.jpg)

[T03 firmware](../code/ossis/main/main.ino) · [T03 test procedure](../code/ossis/tests/T03_independent_stereo/README.md) · [Complete test results](test-results.md#t03-independent-stereo-playback)

> [!NOTE]
> The T02 wireless OTA implementation remains preserved separately and has not yet been integrated into the stereo firmware.

## 18 November: OSSIS V1 mono wearable prototype

Using the shared-amplifier mono setup, we built and tested our first 3D-printed wearable headset (**OSSIS V1**) on 18 November 2026 to evaluate transducer placement, clamping force and real-world listening comfort.

- **Hardware evidence:** [OSSIS V1 wearable photograph](../images/ossis_v1/ossis_v1.jpg) · [V1 demonstration video](https://youtu.be/oZbUPhnJGl8)
- **3D files:** [V1 print-ready 3MF](../cad/3mf/bone_buds_print_ready.3mf) · [V1 component STLs](../cad/stl/parts/)

## T04: Custom single-layer stereo PCB

**PASSED · 28 December 2026.** Rather than building an intermediate perfboard assembly, we designed and etched a custom single-layer stereo PCB in-house at the college lab to replace the temporary breadboard wiring.

### Key PCB updates from T03 bench

- **I²S pinout remapped for clean single-layer routing:** `PIN_BCLK = GPIO 26`, `PIN_WS (LRC) = GPIO 25`, `PIN_DOUT (DIN) = GPIO 27` (updated from `GPIO 22`).
- **Right-channel `SD_MODE` divider:** `1 kΩ` (`R1`, +5V → SD) and `220 Ω` (`R2`, SD → GND), giving ~0.90 V on the right MAX98357A.
- **Power rail filtering:** Added a `470 µF` electrolytic capacitor (`C1`) and a `0.1 µF` ceramic capacitor (`C2`) across the 5 V supply rail.
- **Bring-up lesson:** During initial power-up testing, reversing the MAX98357A breakout orientation caused a power rail short; verifying the physical copper pads against the module pinout (`LRC` toward the ESP32 antenna side, `Vin` toward `C1`) resolved the fault immediately.

**Hardware evidence:** [V1 vs. V2 circuit comparison](../images/ossis_v2/ossis_v1_v2_circuit_comparison.jpeg) · [V2 etched copper side](../images/ossis_v2/ossis_v2_pcb_back.jpeg)

[T04 PCB stereo sketch](../code/ossis/tests/T04_pcb_stereo/T04_pcb_stereo.ino) · [KiCad PCB & 1:1 UV etching files](../cad/pcb/)

## Current prototype

OSSIS now has a working custom-etched stereo PCB (`T04`) running independent left/right 32-bit float DSP over Bluetooth A2DP with an ESP32-WROOM-32, two MAX98357A amplifiers and two bone-conduction transducers.

The final steps for Prototype 1 are printing the updated flexible TPU wearable headset and pocket enclosure, integrating the battery and charging module, and running full wearable validation.

## Next development stages (Completing Prototype 1)

```mermaid
flowchart TD
    t04["T04: Custom single-layer stereo PCB<br/>DONE (28 Dec 2026)"]
    cad["V2 3D-printed TPU headset &<br/>pocket enclosure (IN PROGRESS)"]
    battery["Battery & charging integration<br/>(IN PROGRESS)"]
    validation["Final Prototype 1 validation &<br/>audio optimization (NEXT)"]

    t04 --> cad
    cad --> battery
    battery --> validation

    classDef done fill:#eaf3ec,stroke:#7b9e83,color:#23442a
    classDef next fill:#eaf2f8,stroke:#7896ad,color:#17324b
    classDef future fill:#f5f1e9,stroke:#b29b70,color:#42351e

    class t04 done
    class cad,battery next
    class validation future
```

| Stage | Work | Objective | Status |
| --- | --- | --- | --- |
| T04 | Custom single-layer stereo PCB | Replace temporary breadboard wiring with an etched stereo PCB | **DONE** |
| P1-CAD | V2 3D-printed wearable & casing | Print flexible TPU headset and compact pocket enclosure (`cad/ossis_v2_stl/`) | **IN PROGRESS** |
| P1-PWR | Battery & charging integration | Integrate 1S LiPo battery, charging module and power switch into the casing | **IN PROGRESS** |
| P1-VAL | Final Prototype 1 validation | Validate wearable comfort, audio clarity, battery runtime and reliability | **NEXT** |

## Documentation and references

- [Test results](test-results.md)
- [Bench setup and connections](test-setup.md)
- [Firmware guide](../code/README.md)
- [CAD & 3D printing guide](../cad/README.md)
- [T01: Bluetooth playback](../code/ossis/tests/T01_wroom_bt_a2dp/README.md)
- [T02: Wireless OTA](../code/ossis/tests/T02_mono_ota/README.md)
- [T03: Independent stereo](../code/ossis/tests/T03_independent_stereo/README.md)
- [T04: Custom PCB stereo sketch](../code/ossis/tests/T04_pcb_stereo/T04_pcb_stereo.ino)
- [Documentation index](README.md)