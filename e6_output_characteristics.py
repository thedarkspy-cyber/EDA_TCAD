import numpy as np  # Imports NumPy for gradient and math operations[cite: 1]
import pandas as pd  # Imports Pandas for CSV reading[cite: 1]
import matplotlib.pyplot as plt  # Imports Matplotlib for plotting[cite: 1]

# -----------------------------------------------------------------------------
# 1. Load the four CSV files directly (as done in standard manual examples)
# -----------------------------------------------------------------------------
df_03 = pd.read_csv("E6_0.3.csv")
df_06 = pd.read_csv("E6_0.6.csv")
df_09 = pd.read_csv("E6_0.9.csv")
df_15 = pd.read_csv("E6_1.5.csv")

# -----------------------------------------------------------------------------
# 2. Extract VDS and ID columns for each gate voltage
# -----------------------------------------------------------------------------
vds_03 = df_03['drain OuterVoltage'].values
id_03 = np.abs(df_03['drain TotalCurrent'].values)

vds_06 = df_06['drain OuterVoltage'].values
id_06 = np.abs(df_06['drain TotalCurrent'].values)

vds_09 = df_09['drain OuterVoltage'].values
id_09 = np.abs(df_09['drain TotalCurrent'].values)

vds_15 = df_15['drain OuterVoltage'].values
id_15 = np.abs(df_15['drain TotalCurrent'].values)

# -----------------------------------------------------------------------------
# 3. Calculate gd and ro for the highest VGS (1.5 V)
# -----------------------------------------------------------------------------
# Output conductance gd = d(ID) / d(VDS) in S/um[cite: 2, 4]
gd_15 = np.gradient(id_15, vds_15)
gd_15_mS = gd_15 * 1e3  # Convert S/um to mS/um[cite: 2]

# Small-signal output resistance ro = 1 / gd in kOhm*um[cite: 2, 4]
ro_15_kOhm_um = (1.0 / gd_15) / 1000.0

# Extract saturation values at maximum VDS (1.0 V)[cite: 2]
sat_idx = np.argmax(vds_15)
print("=" * 55)
print("     EXERCISE E6 RESULTS (at highest VGS = 1.5 V)")
print("=" * 55)
print(f"Saturation VDS             : {vds_15[sat_idx]:.2f} V")
print(f"Drain Current (ID)         : {id_15[sat_idx]*1e3:.4f} mA/um")
print(f"Output Conductance (gd)   : {gd_15_mS[sat_idx]:.4f} mS/um")
print(f"Output Resistance (ro)    : {ro_15_kOhm_um[sat_idx]:.4f} kOhm*um")
print("=" * 55)

# -----------------------------------------------------------------------------
# 4. Plotting (Subplot 1: ID-VDS Family | Subplot 2: gd and ro at VGS = 1.5 V)
# -----------------------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# --- Subplot 1: Output Family (Linear Scale) ---
ax1.plot(vds_03, id_03 * 1e3, label=r'$V_{GS} = 0.3$ V')  # Convert A/um to mA/um[cite: 2]
ax1.plot(vds_06, id_06 * 1e3, label=r'$V_{GS} = 0.6$ V')
ax1.plot(vds_09, id_09 * 1e3, label=r'$V_{GS} = 0.9$ V')
ax1.plot(vds_15, id_15 * 1e3, label=r'$V_{GS} = 1.5$ V')

ax1.set_xlabel(r'Drain Voltage $V_{DS}$ (V)')
ax1.set_ylabel(r'Drain Current $I_D$ (mA/$\mu$m)')
ax1.set_title('MOSFET Output Characteristics ($I_D - V_{DS}$)')
ax1.set_ylim(bottom=0)
ax1.grid(True, linestyle='--', alpha=0.6)
ax1.legend()

# --- Subplot 2: Conductance (gd) & Resistance (ro) at VGS = 1.5 V ---
ax2.plot(vds_15, gd_15_mS, 'b-', label=r'$g_d$ (mS/$\mu$m)')
ax2.set_xlabel(r'Drain Voltage $V_{DS}$ (V)')
ax2.set_ylabel(r'Output Conductance $g_d$ (mS/$\mu$m)', color='b')
ax2.tick_params(axis='y', labelcolor='b')
ax2.grid(True, linestyle='--', alpha=0.6)

# Secondary twin y-axis for output resistance ro
ax2_twin = ax2.twinx()
ax2_twin.plot(vds_15, ro_15_kOhm_um, 'r--', label=r'$r_o$ (k$\Omega\cdot\mu$m)')
ax2_twin.set_ylabel(r'Output Resistance $r_o$ (k$\Omega\cdot\mu$m)', color='r')
ax2_twin.tick_params(axis='y', labelcolor='r')
ax2_twin.set_ylim(bottom=0, top=10)

ax2.set_title(r'Output Conductance $g_d$ & Resistance $r_o$ ($V_{GS} = 1.5$ V)')

plt.tight_layout()
plt.savefig('e6_output_characteristics.png', dpi=350)  # Save figure at 350 DPI[cite: 1]
plt.show()