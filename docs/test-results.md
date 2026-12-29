# OSSIS test results

| ID | Test | Status | Evidence |
| --- | --- | --- | --- |
| T01 | Bluetooth A2DP playback | **PASSED** · 24 October 2026 | [Demonstration](https://youtube.com/shorts/Wacn75VJihI) |
| T02 | Wireless OTA | **PASSED** · 29 October 2026 | [Demonstration](https://youtu.be/clWIIejxp3k) · [OTA screenshot](../images/tests/T02/ota-upload-arduino-ide.png) |
| T03 | Independent left/right stereo playback | **PASSED** · 7 November 2026 | [Test sketch](../code/ossis/tests/T03_independent_stereo/T03_independent_stereo.ino) · [Test procedure](../code/ossis/tests/T03_independent_stereo/README.md) |
| V1 | Mono wearable headset prototype | **PASSED** · 18 November 2026 | [V1 photo](../images/ossis_v1/ossis_v1.jpg) · [V1 demonstration](https://youtu.be/oZbUPhnJGl8) |
| T04 | Custom single-layer stereo PCB | **PASSED (PCB)** · 28 December 2026 | [T04 PCB sketch](../code/ossis/tests/T04_pcb_stereo/T04_pcb_stereo.ino) · [PCB comparison](../images/ossis_v2/ossis_v1_v2_circuit_comparison.jpeg) · [Copper side](../images/ossis_v2/ossis_v2_pcb_back.jpeg) |

## T01: Bluetooth A2DP playback

**PASSED · 24 October 2026**

We verified Bluetooth Classic A2DP playback through the ESP32-WROOM-32, I²S, MAX98357A and one bone-conduction transducer.

[Verified sketch](../code/ossis/tests/T01_wroom_bt_a2dp/T01_wroom_bt_a2dp.ino) · [Procedure and DSP settings](../code/ossis/tests/T01_wroom_bt_a2dp/README.md)

## 29 October: Shared-amplifier playback

We tested two Adafruit 8 Ω, 1 W bone-conduction transducers connected in parallel to one MAX98357A amplifier, using a phone as the Bluetooth audio source.

| Check | Observation |
| --- | --- |
| Playback | Clear and loud audio without audible noise |
| Contact position | Clear output at contact points just in front of each ear |
| Surroundings | Surrounding sounds remained audible during playback |
| Sound leakage | No noticeable leakage at normal volume; very faint leakage at maximum volume when listening closely |
| Volume | Maximum volume was unnecessary |
| Laptop source | Slight noise and intermittent breakup; the cause was not isolated |

The two transducers shared one amplifier output. This configuration provided the playback baseline before independent stereo development.

## T02: Wireless OTA

**PASSED · 29 October 2026**

We verified wireless firmware uploads over Wi-Fi using ArduinoOTA on the ESP32-WROOM-32.

Bluetooth playback and wireless OTA operate in separate firmware modes. The ESP32 can enter OTA mode after the initial Bluetooth pairing window or after an established Bluetooth connection is lost.

We successfully uploaded firmware wirelessly and returned to Bluetooth playback.

[Verified sketch](../code/ossis/tests/T02_mono_ota/T02_mono_ota.ino) · [Mode flow and upload procedure](../code/ossis/tests/T02_mono_ota/README.md)

[OTA upload screenshot](../images/tests/T02/ota-upload-arduino-ide.png)

## T03: Independent stereo playback

**PASSED · 7 November 2026**

We successfully tested independent left and right audio playback using:

- 1 × ESP32-WROOM-32 development board
- 2 × MAX98357A I²S amplifier modules
- 2 × Adafruit 8 Ω, 1 W bone-conduction transducers

Both amplifiers receive the shared I²S clock and data connections from the ESP32. Their SD_MODE channel-selection configurations are different, assigning one amplifier to the left channel and the other to the right channel.

Each amplifier drives its own transducer, producing independent stereo output.

### Verification results

| Check | Result |
| --- | --- |
| Bluetooth A2DP connection | **PASSED** |
| Left-channel playback | **PASSED** |
| Right-channel playback | **PASSED** |
| Independent left/right output | **PASSED** |
| Both amplifiers operating together | **PASSED** |
| Separate BCT outputs | **PASSED** |

Independent channel playback was verified using stereo test audio.

### Firmware

[Current main firmware](../code/ossis/main/main.ino) · [T03 test sketch](../code/ossis/tests/T03_independent_stereo/T03_independent_stereo.ino) · [T03 test procedure](../code/ossis/tests/T03_independent_stereo/README.md)

The stereo firmware currently focuses on Bluetooth stereo playback. The wireless OTA functionality from T02 has not yet been integrated into it.

## 18 November: OSSIS V1 mono wearable prototype

**PASSED · 18 November 2026**

We integrated the mono shared-amplifier electronics into our first 3D-printed bone-conduction wearable headset and verified real-world playback and placement.

- **Evidence:** [OSSIS V1 photograph](../images/ossis_v1/ossis_v1.jpg) · [V1 demonstration video](https://youtu.be/oZbUPhnJGl8)

## T04: Custom single-layer stereo PCB

**PASSED (PCB & Amplifier Channels) · 28 December 2026**

We fabricated and populated our in-house etched single-layer stereo PCB (`BCLK = GPIO 26`, `WS = GPIO 25`, `DIN = GPIO 27`, `1 kΩ / 220 Ω` right-channel `SD_MODE` divider, `470 µF` + `0.1 µF` rail decoupling) and ran stereo bring-up tests using [T04_pcb_stereo.ino](../code/ossis/tests/T04_pcb_stereo/T04_pcb_stereo.ino).

### Verification & fault isolation

| Check | Result | Notes |
| --- | --- | --- |
| PCB power-up & ESP32 boot | **PASSED** | Verified after correcting MAX98357A breakout orientation on the headers |
| Bluetooth A2DP & I²S routing (`26 / 25 / 27`) | **PASSED** | Clean audio output with zero PCB trace shorts |
| Dual MAX98357A amplifier channels | **PASSED** | Cross-swapped both MAX98357A modules across headers; both PCB channels drive audio cleanly |
| Transducer #1 (working BCT) | **PASSED** | Plays cleanly on both amplifier outputs |
| Transducer #2 (faulty BCT) | **UNDER INSPECTION** | Cross-swapping both amplifiers and transducers isolated the no-output fault to this specific BCT unit (lead/coil continuity check pending) |

**Hardware evidence:** [V1 vs. V2 circuit comparison](../images/ossis_v2/ossis_v1_v2_circuit_comparison.jpeg) · [V2 etched copper side](../images/ossis_v2/ossis_v2_pcb_back.jpeg) · [PCB source files](../cad/pcb/)

## Next steps (Completing Prototype 1)

With the custom stereo PCB verified, the remaining work completes Prototype 1 as a wearable unit.

| Stage | Work | Status |
| --- | --- | --- |
| T04 | Inspect / repair or replace Transducer #2 lead and re-verify dual-BCT stereo on V2 PCB | **IN PROGRESS** |
| P1-CAD | 3D-print updated flexible TPU headset and pocket enclosure (`cad/ossis_v2_stl/`) | **IN PROGRESS** |
| P1-PWR | Battery and USB-C charging integration inside the pocket casing | **IN PROGRESS** |
| P1-VAL | Final Prototype 1 wearable validation, audio clarity and battery runtime testing | **NEXT** |

[Development log](development-log.md) · [Bench setup](test-setup.md) · [Documentation index](README.md)