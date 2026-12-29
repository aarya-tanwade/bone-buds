# BoneBuds 3D Mechanical Enclosure, Headset & PCB Files

This directory contains the 3D-printable mechanical CAD files (V1 and V2) and the custom single-layer stereo PCB design files for the BoneBuds / OSSIS Prototype 1 hardware.

## Directory Structure

```text
cad/
├── README.md                                  # Mechanical, 3D printing & PCB guide
├── 3mf/
│   └── bone_buds_print_ready.3mf              # V1 multi-part 3MF project with build-plate layout
├── stl/
│   ├── bone_buds_print_ready.stl              # V1 complete print-ready build plate assembly (10 components)
│   └── parts/                                 # V1 individual component STL files
│       ├── 01_Band_U.stl                      # Ergonomic U-shaped neckband frame
│       ├── 02_Rear_pod_base.stl               # Electronics rear pod main housing
│       ├── 03_Rear_pod_lid.stl                # Rear pod snap/screw enclosure lid
│       ├── 04_Electronics_deck.stl            # Internal mounting tray for ESP32, amps, and battery
│       ├── 05_Holder_Left.stl                 # Left bone-conduction transducer temple mount
│       ├── 06_Holder_Right.stl                # Right bone-conduction transducer temple mount
│       ├── 07_Cap_Left.stl                    # Left transducer face retaining cap
│       ├── 08_Cap_Right.stl                   # Right transducer face retaining cap
│       ├── 09_Cable_caps.stl                  # Wire guide and strain relief clips
│       └── 10_Standoff_kit.stl                # Internal PCB standoffs and spacers
├── ossis_v2_stl.zip                           # V2 STL & CAD script archive
├── ossis_v2_stl/
│   └── OSSIS_print_files/                     # V2 flexible TPU headset & pocket enclosure files
│       ├── ALT88x85_case_1_base.stl           # Pocket case base (sized for uncut 88 × 85 mm PCB)
│       ├── ALT88x85_case_2_lid.stl            # Pocket case snap-fit lid (uncut 88 × 85 mm PCB)
│       ├── ALT88x85_case_3_divider_tray.stl   # Internal LiPo-to-PCB protective divider tray
│       ├── case_1_base.stl                    # Compact pocket case base (trimmed 72 × 69 mm PCB)
│       ├── case_2_lid.stl                     # Compact pocket case lid
│       ├── case_3_divider_tray.stl            # Compact case divider tray
│       ├── headset_1_neckband_TPU95A.stl      # Flexible TPU 95A behind-the-neck flex band
│       ├── headset_2_arm_right_TPU95A.stl     # Right over-ear temple arm (TPU 95A)
│       ├── headset_3_arm_left_TPU95A.stl      # Left over-ear temple arm (TPU 95A)
│       ├── headset_4_cup_left_TPU.stl         # Left transducer cup (TPU)
│       ├── headset_4_cup_right_TPU.stl        # Right transducer cup (TPU)
│       ├── headset_6_softpad_left_TPU.stl     # Left soft temple cushion pad (TPU)
│       ├── headset_6_softpad_right_TPU.stl    # Right soft temple cushion pad (TPU)
│       ├── headset_7_rear_hatch_TPU95A.stl    # Rear wire-exit hatch (TPU 95A)
│       ├── cad.py                             # Combined CAD generation script
│       ├── case.py                            # Pocket enclosure CAD script
│       └── head.py                            # TPU headset CAD script
└── pcb/                                       # T04 custom single-layer stereo PCB (KiCad)
    ├── ossis_pcb_project.kicad_pro            # KiCad project file
    ├── ossis_pcb.kicad_pcb                    # Single-layer stereo PCB layout (72 × 69 mm copper)
    ├── ossis_pcb_bom.csv                      # PCB bill of materials
    ├── ossis_pcb_negative_uv_1to1.pdf         # 1:1 UV etching artwork
    └── 3dmodels/                              # 3D STEP models (ESP32 DevKit & MAX98357A)
```

## V2 Modular TPU Headset & Pocket Enclosure (`ossis_v2_stl/`)

V2 separates the electronics into a pocket enclosure (housing the custom etched PCB, 1S LiPo battery, charging module and power switch) and transitions the wearable headset to **TPU 95A** for comfort, flexibility and glue-free assembly.

- **Pocket enclosure variants:**
  - Use **`ALT88x85_case_*`** for the current **uncut `88 × 85 mm` FR4 PCB**.
  - Use **`case_*`** only if the PCB border is trimmed down to the `72 × 69 mm` copper outline.
- **TPU 95A print guidelines:**
  - **Neckband (`headset_1_neckband_TPU95A.stl`):** 25%–30% gyroid infill for balanced spring clamping.
  - **Temple arms (`headset_2/3_arm_*`):** 40% gyroid infill, 4 walls for firm structural hold that still flexes comfortably.
  - **Cups & soft pads:** 15% gyroid infill, 2 walls for skin-contact comfort.
  - **Pocket enclosure (`ALT88x85_case_*`):** PLA or PETG, 0.20 mm layer height, 20%–25% gyroid infill, 3 walls.

## Custom Single-Layer Stereo PCB (`pcb/`)

The `pcb/` folder contains the KiCad layout and 1:1 UV etching artwork for the **T04** in-house etched single-layer stereo board (`72 × 69 mm` copper pattern on an `88 × 85 mm` uncut FR4 substrate).

- **I²S routing:** `BCLK = GPIO 26`, `WS (LRC) = GPIO 25`, `DIN = GPIO 27`.
- **Right-channel `SD_MODE` divider:** `1 kΩ` (+5V → SD) and `220 Ω` (SD → GND) for ~0.90 V right-channel selection.
- **Power filtering:** `470 µF` electrolytic (`C1`) and `0.1 µF` ceramic (`C2`) across the 5 V rail.
- **Assembly note:** Verify physical header pin silkscreen on both MAX98357A modules before powering up—orient both breakouts with **`LRC` facing the ESP32 antenna side** and **`VIN` facing `C1`**.

## V1 Component Overview (`stl/parts/`)

| Part | File | Dimensions (X × Y × Z mm) | Triangles | Function |
| :--- | :--- | :--- | :--- | :--- |
| **01 Band U** | `01_Band_U.stl` | 167.7 × 145.3 × 8.0 | 1,888 | Flexible ergonomic rear neckband structure connecting left & right units |
| **02 Rear Pod Base** | `02_Rear_pod_base.stl` | 102.0 × 68.0 × 26.1 | 1,408 | Houses the ESP32-WROOM-32, dual MAX98357A amplifiers, and battery |
| **03 Rear Pod Lid** | `03_Rear_pod_lid.stl` | 102.0 × 68.0 × 3.6 | 1,648 | Top enclosure cover protecting internal circuitry |
| **04 Electronics Deck** | `04_Electronics_deck.stl` | 100.1 × 64.5 × 6.4 | 1,796 | Internal mounting tray with secure positioning for modules and wiring |
| **05 Holder Left** | `05_Holder_Left.stl` | 23.9 × 23.9 × 11.7 | 668 | Left bone-conduction transducer housing (sized for Adafruit 1674 BCT) |
| **06 Holder Right** | `06_Holder_Right.stl` | 23.9 × 23.9 × 11.7 | 668 | Right bone-conduction transducer housing (sized for Adafruit 1674 BCT) |
| **07 Cap Left** | `07_Cap_Left.stl` | 23.9 × 23.9 × 2.6 | 500 | Retaining cover for the left transducer |
| **08 Cap Right** | `08_Cap_Right.stl` | 23.9 × 23.9 × 2.6 | 500 | Retaining cover for the right transducer |
| **09 Cable Caps** | `09_Cable_caps.stl` | 17.0 × 7.0 × 6.2 | 464 | Cable routing and strain relief |
| **10 Standoff Kit** | `10_Standoff_kit.stl` | 46.0 × 18.0 × 4.2 | 1,184 | Modular mounting standoffs for PCB spacing |

## V1 3D Printing Recommendations

- **Recommended Material:**
  - **Band U:** PETG or tough PLA (PETG recommended for flexibility and fatigue resistance around the neck).
  - **Housings & Deck (Pods, Holders, Caps):** PLA or PETG.
- **Layer Height:** 0.16 mm – 0.20 mm (0.16 mm recommended for transducer holders and thread/snap tolerances).
- **Infill:**
  - Band U: 30%–40% gyroid infill for flexible durability.
  - Pod base & lid: 20% grid/gyroid.
  - Transducer holders: 100% solid or 50%+ for acoustic coupling and rigidity.
- **Walls / Perimeters:** 3–4 walls for structural strength.
- **Supports:** Most parts are designed flat on the print bed; minimal or no supports required when using the provided build plate orientation.