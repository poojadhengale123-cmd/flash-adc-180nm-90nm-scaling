---

### 4. Ready-to-Run Python Script (`scripts/linearity_analysis.py`)

This script uses the exact code-transition voltages from **Tables II & III** of your paper to compute $\varepsilon_k$, $\text{DNL}_k$, $\text{INL}_k$, and $\text{LSB}_{\text{avg}}$, prints a verification summary matching Table IV, and saves a clean comparison chart (`results/linearity_plots.png`).

```python
import numpy as np
import matplotlib.pyplot as plt
import os

# Measured transition voltages (mV) from Spectre transient simulations (Tables II & III)
v_180 = np.array([712.0, 1313.0, 1949.0, 2555.0, 3193.0, 3799.0, 4428.0])
v_90 = np.array([198.4, 288.1, 403.6, 519.5, 640.1, 757.2, 877.4])


def analyze_adc(name: str, vk: np.ndarray, vfs: float):
    k = np.arange(1, len(vk) + 1)
    lsb_ideal = vfs / 8.0  # 3-bit ADC -> 8 segments
    lsb_avg = (vk[-1] - vk[0]) / (len(vk) - 1)

    eps_k = (vk - k * lsb_ideal) / lsb_ideal
    dnl = np.diff(vk) / lsb_avg - 1.0
    inl = (vk - vk[0]) / lsb_avg - (k - 1)

    print(f"\n=== {name} (VFS = {vfs/1000:.1f} V, Ideal LSB = {lsb_ideal:.1f} mV) ===")
    print(f"Mean Code Width (LSB_avg): {lsb_avg:.2f} mV ({lsb_avg/lsb_ideal:.2f} LSB)")
    print(f"First-transition error   : {eps_k[0]:+.2f} LSB ({eps_k[0]*lsb_ideal/vfs*100:.1f}% FS)")
    print(f"Last-transition error    : {eps_k[-1]:+.2f} LSB ({eps_k[-1]*lsb_ideal/vfs*100:.1f}% FS)")
    print(f"Max |DNL|                : {np.max(np.abs(dnl)):.2f} LSB")
    print(f"Max |INL| (end-point)    : {np.max(np.abs(inl)):.2f} LSB")

    return eps_k, dnl, inl


eps_180, dnl_180, inl_180 = analyze_adc("180 nm CMOS", v_180, 5000.0)
eps_90, dnl_90, inl_90 = analyze_adc("90 nm CMOS", v_90, 1000.0)

# Plot DNL, INL, and Transition Error
os.makedirs("results", exist_ok=True)
fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))

codes_k = np.arange(1, 8)
codes_dnl = np.arange(1, 7)

axes[0].plot(codes_k, eps_180, "o-", label="180 nm (5 V)")
axes[0].plot(codes_k, eps_90, "s-", label="90 nm (1 V)")
axes[0].axhline(0, color="gray", linestyle="--", linewidth=0.8)
axes[0].set_title("Transition Error (εk)")
axes[0].set_xlabel("Transition k")
axes[0].set_ylabel("Error (LSB)")
axes[0].grid(True, alpha=0.3)
axes[0].legend()

axes[1].bar(codes_dnl - 0.18, dnl_180, width=0.35, label="180 nm")
axes[1].bar(codes_dnl + 0.18, dnl_90, width=0.35, label="90 nm")
axes[1].axhline(0.5, color="red", linestyle="--", linewidth=0.8, label="±0.5 LSB bound")
axes[1].axhline(-0.5, color="red", linestyle="--", linewidth=0.8)
axes[1].set_title("Differential Nonlinearity (DNL)")
axes[1].set_xlabel("Code Segment (k to k+1)")
axes[1].set_ylabel("DNL (LSB)")
axes[1].grid(True, alpha=0.3)
axes[1].legend()

axes[2].plot(codes_k, inl_180, "o-", label="180 nm")
axes[2].plot(codes_k, inl_90, "s-", label="90 nm")
axes[2].axhline(0.5, color="red", linestyle="--", linewidth=0.8, label="±0.5 LSB bound")
axes[2].axhline(-0.5, color="red", linestyle="--", linewidth=0.8)
axes[2].set_title("End-Point Integral Nonlinearity (INL)")
axes[2].set_xlabel("Transition k")
axes[2].set_ylabel("INL (LSB)")
axes[2].grid(True, alpha=0.3)
axes[2].legend()

plt.tight_layout()
plt.savefig("results/linearity_plots.png", dpi=200)
print("\nSaved plot to results/linearity_plots.png")