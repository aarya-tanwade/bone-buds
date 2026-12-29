# BoneBuds / OSSIS

<img src="images/hero/ossis-masthead.png" alt="OSSIS / BoneBuds Prototype 1" width="720">

We’re building OSSIS, the first BoneBuds prototype: a Bluetooth audio system that delivers sound through bone-conduction transducers.

We have verified Bluetooth playback, wireless firmware updates, independent left/right stereo playback, our V1 3D-printed mono wearable, and a custom etched single-layer stereo PCB. Our Prototype 1 hardware uses an ESP32-WROOM-32, two MAX98357A amplifiers and two separate bone-conduction transducers (BCTs).

We are now completing Prototype 1 with a 3D-printed flexible TPU wearable headset, a compact pocket enclosure and battery-powered operation.

<img src="https://img.shields.io/badge/platform-ESP32--WROOM--32-555" alt="Platform: ESP32-WROOM-32">
<img src="https://img.shields.io/badge/prototype-OSSIS-555" alt="Prototype: OSSIS">
<img src="https://img.shields.io/badge/tests-T01%20%2B%20T02%20%2B%20T03%20%2B%20T04%20passed-2d7a46" alt="Verified tests: T01, T02, T03 and T04 passed">

[Current firmware](code/ossis/main/main.ino) · [Upload guide](code/README.md) · [Bench setup](docs/test-setup.md) · [Test records](docs/test-results.md) · [Development log](docs/development-log.md) · [CAD & PCB](cad/README.md)

## Current status

| Test / Milestone | Scope | Status |
| --- | --- | --- |
| **T01: Bluetooth A2DP playback** | Bluetooth audio reception, DSP and I²S amplification | **PASSED** · 24 October 2026 |
| **T02: Wireless OTA** | Firmware uploads over Wi-Fi using ArduinoOTA | **PASSED** · 29 October 2026 |
| **T03: Independent stereo** | Two MAX98357A amplifiers and two separate BCTs | **PASSED** · 7 November 2026 |
| **OSSIS V1: Mono wearable** | First 3D-printed bone-conduction wearable headset | **PASSED** · 18 November 2026 |
| **T04: Custom stereo PCB** | Single-layer etched PCB with dual MAX98357A & power filtering | **PASSED (PCB)** · 28 December 2026 |
| **Prototype 1 wearable & casing** | 3D-printed TPU headset, pocket enclosure & battery integration | **IN PROGRESS** |

## Audio architecture

The ESP32 receives Bluetooth Classic A2DP audio in two digital channels. Each channel passes through its own independent DSP processing chain before reaching the stereo I²S output.

Both MAX98357A amplifiers receive the shared I²S clock and data connections. Their SD_MODE configurations select different channels, allowing each amplifier to drive its own transducer.

```mermaid
flowchart TD
    phone["Phone / Bluetooth audio source"]
    bt["Bluetooth Classic A2DP"]
    esp["ESP32-WROOM-32"]

    phone --> bt
    bt --> esp

    esp --> dsp["Stereo DSP<br/>32-bit floating-point processing"]

    dsp --> left["Left DSP chain"]
    dsp --> right["Right DSP chain"]

    left --> i2s["Stereo I²S output<br/>44.1 kHz / 16-bit"]
    right --> i2s

    i2s --> bus["Shared BCLK / WS / DIN"]

    bus --> ampL["MAX98357A<br/>Left channel selected"]
    bus --> ampR["MAX98357A<br/>Right channel selected"]

    ampL --> bctL["Left BCT"]
    ampR --> bctR["Right BCT"]

    classDef source fill:#edf3f6,stroke:#7896a8,color:#17324b
    classDef processing fill:#eaf2f8,stroke:#6c91ad,color:#17324b
    classDef hardware fill:#f5f1e9,stroke:#b29b70,color:#42351e
    classDef output fill:#edf4ed,stroke:#83a286,color:#23442a

    class phone,bt source
    class esp,dsp,left,right,i2s,bus processing
    class ampL,ampR hardware
    class bctL,bctR output
```

### DSP configuration

The current stereo firmware uses separate `BoneChannelDSP` instances for left and right audio processing.

| DSP stage | Configured setting | Purpose |
| --- | --- | --- |
| Pre-gain | -4.5 dB | Creates headroom before EQ boosts |
| High-pass | 180 Hz, Q = 0.7071 | Attenuates low-frequency content |
| Peaking EQ | 2.8 kHz, +4 dB, 0.8-octave bandwidth | Emphasizes the presence region |
| High shelf | 5.5 kHz, +2.5 dB, slope = 1.0 | Adjusts high-frequency balance |
| Output limiter | Soft-knee above 90% full scale | Reduces harsh peak clipping |
| Master volume | 1.0 | Output scaling |

The DSP chain uses 32-bit floating-point calculations, followed by a soft-knee limiter and a signed 16-bit safety clamp.

The configured I²S format is **44.1 kHz, 16-bit, two channels**. Hardware APLL is enabled in the current firmware.

[Current DSP implementation](code/ossis/main/main.ino) · [T03 test documentation](code/ossis/tests/T03_independent_stereo/README.md) · [T04 PCB stereo sketch](code/ossis/tests/T04_pcb_stereo/T04_pcb_stereo.ino)

## T01: Bluetooth A2DP playback

**PASSED · 24 October 2026.** We verified Bluetooth Classic A2DP streaming through the ESP32-WROOM-32, MAX98357A and one bone-conduction transducer.

[Verified T01 sketch](code/ossis/tests/T01_wroom_bt_a2dp/T01_wroom_bt_a2dp.ino) · [Reproduce the test](code/ossis/tests/T01_wroom_bt_a2dp/README.md) · [Bench wiring](docs/test-setup.md)

### 29 October: Shared-amplifier playback

We subsequently tested two Adafruit 8 Ω, 1 W BCTs connected in parallel to one MAX98357A amplifier, using a phone as the Bluetooth source.

Audio was clear and loud at the contact points just in front of each ear, while surrounding sounds remained audible. Maximum volume was unnecessary.

There was no noticeable sound leakage at normal listening volume and only very faint leakage at maximum volume when listening closely.

Laptop streaming produced slight noise and intermittent breakup, so we selected a phone as our reference source for subsequent testing.

[<img src="https://img.youtube.com/vi/Wacn75VJihI/hqdefault.jpg" alt="T01 Bluetooth playback demonstration" width="440">](https://youtube.com/shorts/Wacn75VJihI)

[Recorded observations](docs/test-results.md#t01-bluetooth-a2dp-playback)

## T02: Wireless OTA

**PASSED · 29 October 2026.** We verified wireless firmware uploads on the ESP32-WROOM-32 using ArduinoOTA over Wi-Fi.

OTA allows us to upload firmware through Arduino IDE without a USB data connection after the initial USB installation.

Bluetooth playback and OTA operate on separate boots. The firmware saves the operating mode using Preferences before restarting.

### Operating modes

```mermaid
flowchart TD
    boot{"Boot: saved operating mode?"}

    boot -->|Bluetooth or unset| bt["Bluetooth mode<br/>Wi-Fi off"]
    boot -->|OTA| ota["Wi-Fi access point<br/>ArduinoOTA active"]

    bt -->|Connected within 20 s| play["Bluetooth audio playback"]
    bt -->|No initial connection| save["Save OTA mode / restart"]

    play -->|Connection lost for 3 s| save

    save --> ota

    ota --> upload["Wireless firmware upload<br/>Port 3232"]
    upload -->|Upload error| ota
    upload -->|Upload complete| restart["Save Bluetooth mode / restart"]

    ota -->|Start Bluetooth button| restart
    restart --> boot
```

- **Bluetooth mode:** Pair within the initial 20-second connection window. Once connected, audio mode remains active.
- **Disconnection:** Losing an established Bluetooth connection for 3 seconds triggers OTA mode. Pausing music while still connected does not.
- **OTA mode:** The ESP32 runs a Wi-Fi access point and ArduinoOTA on port 3232. There is no automatic OTA timeout.
- **Return to playback:** A completed firmware update saves Bluetooth mode for the next boot.
- **Manual return:** The **Start Bluetooth** button at `http://192.168.4.1` saves Bluetooth mode and restarts the board.

<details>
<summary>Detailed OTA procedure and operating notes</summary>

1. Install the firmware over USB initially.
2. Leave Bluetooth unconnected for 20 seconds, or disconnect an established connection and wait 3 seconds.
3. Connect your computer to the ESP32 Wi-Fi access point.
4. Open `http://192.168.4.1` to check OTA mode.
5. Select the ESP32 network port in Arduino IDE and upload the firmware.
6. Wait for the update to complete and the board to restart.
7. Reconnect to the Bluetooth audio device.

The web page controls the operating mode; it is not a firmware upload form.

The saved mode survives a reset. A reset alone does not exit OTA mode.

</details>

| Demonstration | Arduino IDE record |
| :---: | :---: |
| [<img src="https://img.youtube.com/vi/clWIIejxp3k/hqdefault.jpg" alt="T02 wireless OTA demonstration" width="360">](https://youtu.be/clWIIejxp3k) | [<img src="images/tests/T02/ota-upload-arduino-ide.png" alt="OTA upload in progress in Arduino IDE" width="360">](images/tests/T02/ota-upload-arduino-ide.png) |
| Wireless firmware update | **OTA upload in progress** |

[T02 sketch](code/ossis/tests/T02_mono_ota/T02_mono_ota.ino) · [Mode flowchart and upload procedure](code/ossis/tests/T02_mono_ota/README.md) · [Test record](docs/test-results.md#t02-wireless-ota)

## T03: Independent Stereo Playback

**PASSED · 7 November 2026.** We successfully verified independent left and right audio playback using two MAX98357A amplifier modules and two separate bone-conduction transducers.

Each amplifier receives the same I²S clock and data signals but selects a different digital channel through its SD_MODE configuration.

The left amplifier drives the left BCT, and the right amplifier drives the right BCT.

### Hardware architecture

```mermaid
flowchart LR
    esp["ESP32-WROOM-32"]

    esp --> bus["Shared I²S bus<br/>T03 Bench: GPIO 26 / 25 / 22<br/>T04 PCB: GPIO 26 / 25 / 27"]

    bus --> left["Left MAX98357A"]
    bus --> right["Right MAX98357A"]

    left --> bctL["Left BCT"]
    right --> bctR["Right BCT"]
```

### Channel selection

The two amplifiers use different SD_MODE configurations:

| Amplifier | SD_MODE connection | Selected channel |
| --- | --- | --- |
| Left | Direct +5V connection | Left |
| Right | 1 kΩ / 230 Ω (T03 bench) or 1 kΩ / 220 Ω (T04 PCB) resistor divider | Right |

The tested right-channel resistor arrangement uses:

- 1 kΩ (Brown - Black - Red - Gold) from +5V to SD_MODE.
- 230 Ω (T03 bench) / 220 Ω (Red - Red - Brown - Gold, T04 PCB) from SD_MODE to GND.

> [!WARNING]
> Keep the speaker outputs of the two MAX98357A amplifiers electrically separate. Each amplifier drives only its own BCT.

### Hardware evidence

The photograph below documents our actual T03 stereo bench configuration.

[<img src="images/tests/T03/t03-stereo-hardware-setup.jpg" alt="OSSIS T03 stereo hardware showing ESP32-WROOM-32, two MAX98357A amplifiers and two separate bone-conduction transducers" width="760">](images/tests/T03/t03-stereo-hardware-setup.jpg)

*OSSIS T03: Independent left and right audio playback using two amplifier modules.*

### Verification results

| Check | Result |
| --- | --- |
| Bluetooth A2DP connection | **PASSED** |
| Left-channel playback | **PASSED** |
| Right-channel playback | **PASSED** |
| Independent left/right output | **PASSED** |
| Both amplifiers operating together | **PASSED** |
| Separate BCT outputs | **PASSED** |

We verified independent channel playback using stereo test audio.

[T03 test sketch](code/ossis/tests/T03_independent_stereo/T03_independent_stereo.ino) · [T03 test procedure](code/ossis/tests/T03_independent_stereo/README.md) · [T03 test record](docs/test-results.md#t03-independent-stereo-playback)

## T04: Prototype 1 — V1 (Mono) to V2 (Custom Stereo PCB)

Our first wearable iteration (**V1**, 18 November 2026) validated single-amplifier mono playback on a 3D-printed headset. For **V2 / T04** (28 December 2026), we moved from breadboard wiring to an in-house etched single-layer stereo PCB (`cad/pcb/ossis_pcb.kicad_pcb`) supporting independent left/right MAX98357A amplification.

- **V2 PCB I²S bus:** `BCLK = GPIO 26`, `WS (LRC) = GPIO 25`, `DIN = GPIO 27`.
- **Power filtering & channel select:** `470 µF` electrolytic (`C1`) and `0.1 µF` ceramic (`C2`) across the 5 V rail, with a `1 kΩ / 220 Ω` divider (~0.90 V) on the right amplifier's `SD_MODE` pin.
- **Verification note:** Cross-swapping both MAX98357A modules confirmed both PCB amplifier channels pass cleanly; one BCT unit is currently under inspection after isolating a no-output fault to that transducer.
- **PCB & V2 CAD files:** [T04 PCB stereo firmware](code/ossis/tests/T04_pcb_stereo/T04_pcb_stereo.ino) · [KiCad PCB & 1:1 UV etching PDF](cad/pcb/) · [V2 3D print files](cad/ossis_v2_stl/OSSIS_print_files/)

### OSSIS V1 (Mono Wearable Prototype — 18 November 2026)

| OSSIS V1 Headset | V1 Demonstration Video |
| :---: | :---: |
| [<img src="images/ossis_v1/ossis_v1.jpg" alt="OSSIS V1 mono bone-conduction wearable prototype" width="360">](images/ossis_v1/ossis_v1.jpg) | [<img src="https://img.youtube.com/vi/oZbUPhnJGl8/hqdefault.jpg" alt="OSSIS V1 mono prototype demonstration" width="360">](https://youtu.be/oZbUPhnJGl8) |
| First 3D-printed mono headset prototype | **Watch V1 mono demo on YouTube** |

### OSSIS V2 (Custom Etched Stereo PCB — 28 December 2026)

| V1 vs. V2 Circuit Comparison | V2 Etched Copper Back Side |
| :---: | :---: |
| [<img src="images/ossis_v2/ossis_v1_v2_circuit_comparison.jpeg" alt="Comparison between OSSIS V1 wired circuit and V2 custom PCB" width="360">](images/ossis_v2/ossis_v1_v2_circuit_comparison.jpeg) | [<img src="images/ossis_v2/ossis_v2_pcb_back.jpeg" alt="OSSIS V2 single-layer etched PCB copper traces" width="360">](images/ossis_v2/ossis_v2_pcb_back.jpeg) |
| Breadboard wiring vs. compact V2 stereo PCB | In-house etched single-layer copper side |

## Bill of Materials

Our Prototype 1 build uses one ESP32 development board, two amplifier modules, two bone-conduction transducers and TPU 95A filament for the 3D-printed wearable parts.

| Reference photo | Part and use | Qty | Unit cost | Total |
| :---: | --- | :---: | ---: | ---: |
| <img src="images/components/esp32-wroom-reference.jpg" alt="ESP32-WROOM development board" width="130"> | [ESP32-WROOM-32 development board](https://docs.espressif.com/projects/esp-idf/en/v4.4/esp32/hw-reference/esp32/get-started-devkitc.html)<br>38 pins; Bluetooth, DSP, I²S and Wi-Fi | 1 | ₹400 | ₹400 |
| <img src="images/components/max98357a-reference.jpg" alt="MAX98357A amplifier breakout" width="110"> | [MAX98357A amplifier](https://www.hubtronics.in/max98357a-stereo-amplifier-module)<br>I²S input, mono Class-D output | 2 | ₹200 | ₹400 |
| <img src="images/components/adafruit-bct-1674.jpg" alt="Adafruit 1674 bone-conduction transducer" width="130"> | [Adafruit BCT, product 1674](https://www.adafruit.com/product/1674)<br>8 Ω, 1 W RMS each | 2 | ₹700 | ₹1,400 |
| — | [TPU 95A 3D-printing filament (1.75 mm, 1 kg spool)](https://robu.in/product/pro-range-tpu-95a-filament-1-75mm-1-kg-spool-black/)<br>Flexible wearable headband, cushion cups and cable clips | 1 spool | ₹1,400 | ₹1,400 |
| | **Estimated hardware total** | | | **₹3,600** |

The custom single-layer PCB was etched in-house at the college lab at no added cost; passive components (1 kΩ and 220 Ω/230 Ω resistors, capacitors and headers) are existing lab stock and are not included above. Only a small fraction of the 1 kg TPU spool is consumed per headset print.

### Wiring

The current setup uses shared I²S connections (`GPIO 26 / 25 / 22` on the T03 bench build; `GPIO 26 / 25 / 27` on the T04 custom PCB) and independent amplifier outputs.

[Connection table and SD_MODE wiring](docs/test-setup.md)

[Physical T03 hardware setup](images/tests/T03/t03-stereo-hardware-setup.jpg)

The older [shared-amplifier wiring diagram](images/diagrams/ossis-wiring.svg) documents the earlier two-BCT mono configuration, not the current independent stereo setup. The original [T01 wiring diagram](images/diagrams/t01-wiring.svg) is retained as a historical reference.

## Firmware and repository

> [!IMPORTANT]
> **Current firmware:** [main.ino](code/ossis/main/main.ino) contains the stereo DSP implementation, and [T04_pcb_stereo.ino](code/ossis/tests/T04_pcb_stereo/T04_pcb_stereo.ino) maps `PIN_DOUT` to `GPIO 27` for the etched V2 PCB. Wireless OTA (T02) is currently kept as a separate test sketch.

```text
code/
  README.md
  ossis/
    main/
      main.ino                       Current stereo firmware
    tests/
      T01_wroom_bt_a2dp/
        T01_wroom_bt_a2dp.ino        Bluetooth playback baseline
        README.md
      T02_mono_ota/
        T02_mono_ota.ino             Wireless OTA experiment
        README.md
      T03_independent_stereo/
        T03_independent_stereo.ino   Independent stereo bench test
        README.md
      T04_pcb_stereo/
        T04_pcb_stereo.ino           Custom V2 PCB stereo test (GPIO 26/25/27)

cad/
  README.md                          Mechanical specifications & 3D printing guide
  3mf/
    bone_buds_print_ready.3mf        V1 multi-part 3MF project
  stl/
    bone_buds_print_ready.stl        V1 print-ready build plate assembly (10 components)
    parts/                           V1 individual component STLs
  ossis_v2_stl/
    OSSIS_print_files/               V2 TPU headset & pocket enclosure STLs + CAD scripts
  ossis_v2_stl.zip                   V2 STL archive
  pcb/
    ossis_pcb_project.kicad_pro      KiCad project
    ossis_pcb.kicad_pcb              Single-layer stereo PCB layout
    ossis_pcb_bom.csv                PCB bill of materials
    ossis_pcb_negative_uv_1to1.pdf   1:1 UV etching artwork
    3dmodels/                        ESP32 & MAX98357A STEP models

docs/
  README.md                          Documentation index
  test-setup.md                      Current hardware connections
  test-results.md                    Verified test records
  development-log.md                 Engineering history

images/
  hero/                              Project masthead
  components/                        Hardware reference photos
  diagrams/                          Architecture and wiring diagrams
  ossis_v1/
    ossis_v1.jpg                     V1 mono wearable prototype
  ossis_v2/
    ossis_v1_v2_circuit_comparison.jpeg   V1 vs. V2 circuit comparison
    ossis_v2_pcb_back.jpeg           V2 etched copper side
  tests/
    T02/                             OTA test evidence
    T03/                             Stereo hardware evidence
```

[Documentation index](docs/README.md) · [Test results](docs/test-results.md) · [Development log](docs/development-log.md) · [Firmware guide](code/README.md)

## Next work (Completing Prototype 1)

With independent stereo playback and the custom PCB verified, the remaining work completes Prototype 1 as a self-contained wearable unit.

| Work | State | Next action |
| --- | --- | --- |
| **Custom single-layer PCB (T04)** | Done | Etched and verified stereo PCB replacing the breadboard setup |
| **3D mechanical design & print** | In progress | Print updated flexible TPU headset and pocket enclosure from `cad/ossis_v2_stl/` |
| **Battery integration** | In progress | Integrate 1S LiPo battery and charging module into the pocket casing |
| **Final Prototype 1 testing** | Next | Validate wearable comfort, audio clarity, battery runtime and reliability |

[Development log](docs/development-log.md) · [Test results](docs/test-results.md) · [Bench setup](docs/test-setup.md)