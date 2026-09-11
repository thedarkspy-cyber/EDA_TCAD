import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

file_low_vds = "E5_0.05.csv"   # Low VDS (0.05 V) dataset
file_high_vds = "E5_0.4.csv"   # High VDS (0.40 V) dataset

df_low = pd.read_csv(file_low_vds)
df_high = pd.read_csv(file_high_vds)

vgs_low = df_low['gate OuterVoltage'].values
id_low = np.abs(df_low['drain TotalCurrent'].values)

vgs_high = df_high['gate OuterVoltage'].values
id_high = np.abs(df_high['drain TotalCurrent'].values)

def extract_e5_parameters(vgs, id_curr):
    # Calculate transconductance gm = d(ID) / d(VGS)
    gm = np.gradient(id_curr, vgs)
    
    # Locate peak transconductance point (gm_max)
    max_gm_idx = np.argmax(gm)
    vgs_peak = vgs[max_gm_idx]
    id_peak = id_curr[max_gm_idx]
    gm_max = gm[max_gm_idx]
    
    # Linear extrapolation for VTH: VTH = VGS_peak - (ID_peak / gm_max)
    vth = vgs_peak - (id_peak / gm_max)
    
    # Subthreshold Slope (SS = d(VGS) / d(log10(ID))) in mV/decade
    log10_id = np.log10(id_curr + 1e-20)  # Avoid log(0)
    d_log_id_d_vgs = np.gradient(log10_id, vgs)
    
    # SS is inverse of peak slope in subthreshold region * 1000 (mV/dec)
    ss_val = (1.0 / np.max(d_log_id_d_vgs)) * 1000.0
    
    return vth, ss_val, vgs_peak, id_peak, gm_max

# Extract parameters
vth_low, ss_low, vgs_p_low, id_p_low, gm_p_low = extract_e5_parameters(vgs_low, id_low)
vth_high, ss_high, vgs_p_high, id_p_high, gm_p_high = extract_e5_parameters(vgs_high, id_high)

print("=" * 55)
print("       EXERCISE E5 PARAMETER EXTRACTION RESULTS")
print("=" * 55)
print(f"VDS = 0.05 V -> VTH: {vth_low:.3f} V  | SS: {ss_low:.2f} mV/dec")
print(f"VDS = 0.40 V -> VTH: {vth_high:.3f} V  | SS: {ss_high:.2f} mV/dec")
print("=" * 55)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# --- Plot 1: Linear Scale ---
ax1.plot(vgs_low, id_low * 1e3, 'b-', label=r'$V_{DS} = 0.05$ V')  # A/um to mA/um
ax1.plot(vgs_high, id_high * 1e3, 'r-', label=r'$V_{DS} = 0.40$ V')

# Extrapolation tangent line for VDS = 0.40V
v_extrap = np.linspace(vth_high, vgs_p_high + 0.3, 50)
id_extrap = gm_p_high * (v_extrap - vth_high) * 1e3
ax1.plot(v_extrap, id_extrap, 'k--', label=f'Extrapolation ($V_{{TH}} = {vth_high:.2f}$ V)')

ax1.set_xlabel(r'Gate Voltage $V_{GS}$ (V)')
ax1.set_ylabel(r'Drain Current $I_D$ (mA/$\mu$m)')
ax1.set_title('Transfer Characteristics (Linear Scale)')
ax1.set_ylim(bottom=0)
ax1.grid(True, linestyle='--', alpha=0.6)
ax1.legend()

# --- Plot 2: Logarithmic Scale ---
ax2.semilogy(vgs_low, id_low, 'b-', label=r'$V_{DS} = 0.05$ V')
ax2.semilogy(vgs_high, id_high, 'r-', label=r'$V_{DS} = 0.40$ V')

ax2.set_xlabel(r'Gate Voltage $V_{GS}$ (V)')
ax2.set_ylabel(r'Drain Current $I_D$ (A/$\mu$m)')
ax2.set_title('Transfer Characteristics (Log Scale)')
ax2.grid(True, which="both", linestyle='--', alpha=0.6)
ax2.legend()

plt.tight_layout()
plt.savefig("e5_transfer_characteristics.png", dpi=350)
plt.show()