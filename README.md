# Buck Converter — 12 V → 5 V, 200 kHz: design, simulation and hardware

Non-synchronous buck converter (12 V → 5 V, 0.45 A, 200 kHz), taken through a calculation → LTspice → hardware workflow and characterised on the bench.

![Hardware setup](Hardware/report/img/hw_top_annotated.jpg)

## Hardware

- **Power stage:** IRFZ44N MOSFET, 1N5822 Schottky diode, 110 µH inductor, low-side switch on breadboard
- **Gate driver:** IR2110
- **PWM:** Arduino Uno Timer1, register-level Fast PWM at 200 kHz, duty set with a potentiometer ([PWM_200kHz.ino](PWM_200kHz/PWM_200kHz.ino))

![Schematic](Hardware/buck_lowside_schematic.png)

## Results

| Quantity | Result |
|---|---|
| Design calculations vs LTspice | Duty cycle, CCM critical inductance, inductor and capacitor ripple and device stresses agree within a few percent |
| Efficiency | 76–82 % over 3.1–6.5 V output |
| Gate-driver propagation delay | ≈ 150 ns |
| Output ripple | ≈ 80× the ideal-capacitor value, dominated by capacitor ESR (≈ 0.9 Ω) |
| Turn-off overshoot | 22 V peak with ≈ 8 MHz ringing from ≈ 0.5 µH stray loop inductance, identified with a compensated 10× probe |

Measurements were taken on an analog oscilloscope, with differential measurement for the floating output.

## Files

| Path | Content |
|---|---|
| [Hardware/report/buck_report.pdf](Hardware/report/buck_report.pdf) | Full test report: calculations, LTspice, measurements |
| `Hardware/report/` | Report source (HTML), images, bench video |
| `Hardware/linkedin/` | Summary carousel and photos |
| `Hardware/make_schematic.py` | Script that draws the schematic |
| `PWM_200kHz/` | Arduino PWM firmware |

Tools: LTspice, Arduino (AVR registers), Python, oscilloscope.
