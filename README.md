# Performance Analysis of a 3-bit Flash ADC with Technology Scaling (180 nm → 90 nm)

![Tools](https://img.shields.io/badge/EDA-Cadence%20Virtuoso%20%26%20Spectre-blue)
![Nodes](https://img.shields.io/badge/CMOS%20Nodes-180%20nm%20%7C%2090%20nm-orange)
![Analysis](https://img.shields.io/badge/Metrics-Offset%20%7C%20DNL%20%7C%20INL%20%7C%20AC%20Gain-green)

Design, transient verification, and static linearity comparison of a **3-bit Flash Analog-to-Digital Converter (ADC)** implemented in **180 nm (VDD = 5 V)** and **90 nm (VDD = 1 V)** CMOS technologies using Cadence Virtuoso and Spectre.

---

## Architecture Overview

A 3-bit Flash ADC performs single-step conversion using $2^N - 1 = 7$ parallel comparators:

1. **Resistor Ladder:** Divides the full-scale reference $V_{\text{FS}}$ into $8$ equal segments ($7$ tap references, $V_k = k \cdot \text{LSB}$).
2. **7 Open-Loop Comparators:** Two-stage CMOS operational amplifiers comparing $V_{\text{in}}$ against each ladder tap to produce a 7-bit thermometer code ($T_1 \dots T_7$).
3. **Static CMOS Priority Encoder:** Converts the thermometer code into binary output $D_2 D_1 D_0$ using 4 NOT, 4 AND, and 4 OR gates:
   - $D_2 = T_4$
   - $D_1 = T_6 + T_2 \cdot \neg T_4$
   - $D_0 = T_1 \cdot \neg T_2 + T_3 \cdot \neg T_4 + T_5 \cdot \neg T_6 + T_7$

![3-bit Flash ADC Circuit Diagram](images/Circuit_diagram_flash_ADC.png)

---

## 180 nm Comparator Sizing (Two-Stage Op-Amp)

| Block | Devices | Sizing |
| :--- | :--- | :--- |
| Input differential pair | NM3, NM4 | $W = 400\text{ nm},\ L = 180\text{ nm}$ |
| Active current-mirror load | PM4, PM5 | $W = 5.625\ \mu\text{m},\ L = 180\text{ nm}$ |
| Tail current source | NM1 | $W = 1.62\ \mu\text{m},\ L = 180\text{ nm}$ |
| Second stage (CS + load) | PM3, NM5 | $W = 35.26\ \mu\text{m},\ 5.22\ \mu\text{m}$ |
| Compensation & load caps | C1, C0 | $3\text{ pF}$ Miller, $10\text{ pF}$ load |
| Bias network | R0, PM0/PM1, NM0/NM2 | $R_0 = 340.32\text{ k}\Omega$ |

*(Logic gates in 180 nm use $L = 180\text{ nm}$; NOT: $W = 2\ \mu\text{m}$; AND/OR: PMOS $W = 2.02\ \mu\text{m}$, NMOS $W = 850\text{ nm}$.)*

---

## Simulation Setup

| Parameter | 180 nm Design | 90 nm Design |
| :--- | :--- | :--- |
| Resolution | 3-bit (7 comparators) | 3-bit (7 comparators) |
| Supply ($V_{\text{DD}}$) | 5 V | 1 V |
| Ideal LSB ($V_{\text{FS}}/8$) | 625 mV | 125 mV |
| Input Ramp ($0 \to V_{\text{DD}}$ in $90\ \mu\text{s}$) | 0–5 V (55.6 mV/µs) | 0–1 V (11.1 mV/µs) |
| Simulator | Spectre (100 µs transient) | Spectre (100 µs transient + AC) |

---

## Results: 180 nm vs. 90 nm Comparison

| Metric | 180 nm (5 V) | 90 nm (1 V) |
| :--- | :--- | :--- |
| Functionality & Monotonicity | `000` → `111` (monotonic) | `000` → `111` (monotonic) |
| Mean Code Width ($\text{LSB}_{\text{avg}}$) | 619.4 mV (0.99 LSB) | 113.2 mV (0.91 LSB) |
| First-Transition Error ($\varepsilon_1$) | +0.14 LSB (1.7% FS) | +0.59 LSB (7.3% FS) |
| Last-Transition Error ($\varepsilon_7$) | +0.09 LSB (1.1% FS) | +0.02 LSB (0.2% FS) |
| **Max \|DNL\|** | **0.03 LSB** | **0.21 LSB** |
| **Max \|INL\| (End-Point)** | **0.03 LSB** | **0.21 LSB** |
| MSB 10–90% Transition Time | ≈ 1.5 µs | ≈ 5.0 µs |
| Equivalent Input Decision Span | ≈ 82 mV (1.6% FS) | ≈ 56 mV (5.6% FS) |
| Comparator DC Gain (90 nm) | — | ≈ 32.8 V/V (30.3 dB) |

![DNL and INL Linearity Comparison](results/linearity_plots.png)

### Key Takeaways
- **Power vs. Accuracy Trade-off:** Scaling $V_{\text{DD}}$ from 5 V to 1 V offers up to a **$25\times$** theoretical reduction in dynamic switching power ($\propto V_{\text{DD}}^2$), at the cost of **≈ 7× worse static linearity** (0.03 LSB → 0.21 LSB), though both remain within ±0.5 LSB (no missing codes).
- **Wider Decision Region at 90 nm:** The 90 nm comparator's low DC gain ($\approx 32.8\text{ V/V}$, $f_{-3\text{dB}} \approx 0.32\text{ MHz}$, $\text{UGF} \approx 11\text{ MHz}$) widens its decision region ($V_{\text{tr}} \approx V_{\text{sw}}/A_v$) to **5.6% FS** ($3.4\times$ wider relative to full scale than 180 nm).
- **LSB Pulse-Width Asymmetry (90 nm):** Prolonged initial `000` state compresses the first `D0` high pulse to 8.07 µs before subsequent pulses stabilize at 10.4–10.8 µs.

---

## Documentation
- 📄 [IEEE Paper: Performance Analysis of Flash ADC with Technology Scaling from 180 nm to 90 nm (PDF)](docs/Performance%20Analysis%20of%20Flash%20ADC%20with%20Technology%20Scaling%20from%20180%20nm%20to%2090%20nm.pdf)
- 📊 [Project Presentation (PPTX)](docs/Flash%20ADC.pptx)

---

## Reproducing the Linearity Analysis

```bash
pip install -r scripts/requirements.txt
python scripts/linearity_analysis.py
```

## Created By
- **Pooja Dhengale**
- *Department of Electronics and Telecommunication, Vidyalankar Institute of Technology, Mumbai*
