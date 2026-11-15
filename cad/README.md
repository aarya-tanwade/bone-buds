# BoneBuds 3D Mechanical Enclosure & Print Files

This directory contains the 3D-printable CAD files for the BoneBuds / OSSIS wearable bone-conduction headset prototype.

## Directory Structure

```text
cad/
├── README.md                          # Mechanical specifications and 3D printing guide
├── 3mf/
│   └── bone_buds_print_ready.3mf      # Multi-part 3MF project with build-plate layout and object metadata
└── stl/
    ├── bone_buds_print_ready.stl      # Complete print-ready build plate assembly (all 10 components)
    └── parts/                         # Individual component STL files
        ├── 01_Band_U.stl              # Ergonomic U-shaped neckband frame
        ├── 02_Rear_pod_base.stl       # Electronics rear pod main housing
        ├── 03_Rear_pod_lid.stl        # Rear pod snap/screw enclosure lid
        ├── 04_Electronics_deck.stl    # Internal mounting tray for ESP32, amps, and battery
        ├── 05_Holder_Left.stl         # Left bone-conduction transducer temple mount
        ├── 06_Holder_Right.stl        # Right bone-conduction transducer temple mount
        ├── 07_Cap_Left.stl            # Left transducer face retaining cap
        ├── 08_Cap_Right.stl           # Right transducer face retaining cap
        ├── 09_Cable_caps.stl          # Wire guide and strain relief clips
        └── 10_Standoff_kit.stl        # Internal PCB standoffs and spacers
```

## Component Overview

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

## 3D Printing Recommendations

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
