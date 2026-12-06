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
| Supply ($V_{\text{DD}}$) | $5\text{ V}$ | $1\text{ V}$ |
| Ideal LSB ($V_{\text{FS}}/8$) | $625\text{ mV}$ | $125\text{ mV}$ |
| Input Ramp ($0 \to V_{\text{DD}}$ in $90\ \mu\text{s}$) | $0\text{–}5\text{ V}$ ($55.6\text{ mV}/\mu\text{s}$) | $0\text{–}1\text{ V}$ ($11.1\text{ mV}/\mu\text{s}$) |
| Simulator | Spectre ($100\ \mu\text{s}$ transient) | Spectre ($100\ \mu\text{s}$ transient + AC) |

---

## Results: 180 nm vs. 90 nm Comparison

| Metric | 180 nm ($5\text{ V}$) | 90 nm ($1\text{ V}$) |
| :--- | :--- | :--- |
| Functionality & Monotonicity | $000 \to 111$ (monotonic) | $000 \to 111$ (monotonic) |
| Mean Code Width ($\text{LSB}_{\text{avg}}$) | $619.4\text{ mV}$ ($0.99\text{ LSB}$) | $113.2\text{ mV}$ ($0.91\text{ LSB}$) |
| First-Transition Error ($\varepsilon_1$) | $+0.14\text{ LSB}$ ($1.7\%\text{ FS}$) | $+0.59\text{ LSB}$ ($7.3\%\text{ FS}$) |
| Last-Transition Error ($\varepsilon_7$) | $+0.09\text{ LSB}$ ($1.1\%\text{ FS}$) | $+0.02\text{ LSB}$ ($0.2\%\text{ FS}$) |
| **Max $\|\text{DNL}\|$** | **$0.03\text{ LSB}$** | **$0.21\text{ LSB}$** |
| **Max $\|\text{INL}\|$ (End-Point)** | **$0.03\text{ LSB}$** | **$0.21\text{ LSB}$** |
| MSB $10\text{–}90\%$ Transition Time | $\approx 1.5\ \mu\text{s}$ | $\approx 5.0\ \mu\text{s}$ |
| Equivalent Input Decision Span | $\approx 82\text{ mV}$ ($1.6\%\text{ FS}$) | $\approx 56\text{ mV}$ ($5.6\%\text{ FS}$) |
| Comparator DC Gain (90 nm) | — | $\approx 32.8\text{ V/V}$ ($30.3\text{ dB}$) |

### Key Takeaways
- **Power vs. Accuracy Trade-off:** Scaling $V_{\text{DD}}$ from $5\text{ V}$ to $1\text{ V}$ offers up to a **$25\times$** theoretical reduction in dynamic switching power ($\propto V_{\text{DD}}^2$), at the cost of **$\approx 7\times$ worse static linearity** ($0.03\text{ LSB} \to 0.21\text{ LSB}$), though both remain within $\pm 0.5\text{ LSB}$ (no missing codes).
- **Wider Decision Region at 90 nm:** The 90 nm comparator's low DC gain ($\approx 32.8\text{ V/V}$, $f_{-3\text{dB}} \approx 0.32\text{ MHz}$, $\text{UGF} \approx 11\text{ MHz}$) widens its decision region ($V_{\text{tr}} \approx V_{\text{sw}}/A_v$) to $5.6\%\text{ FS}$ ($3.4\times$ wider relative to full scale than 180 nm).
- **LSB Pulse-Width Asymmetry (90 nm):** Prolonged initial `000` state compresses the first `D0` high pulse to $8.07\ \mu\text{s}$ before subsequent pulses stabilize at $10.4\text{–}10.8\ \mu\text{s}$.

---

## Reproducing the Linearity Analysis

```bash
pip install -r scripts/requirements.txt
python scripts/linearity_analysis.py