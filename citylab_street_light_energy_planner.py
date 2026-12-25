ZONES = [  # name, lamp count, watts each, profile name
    ("Arterial roads", 2400, 120, "arterial"),
    ("Residential", 5200, 60, "residential"),
    ("Parks & paths", 900, 40, "park"),
]
# dimming level by hour block (18:00 -> 06:00, 12 hours)
PROFILES = {
    "arterial":    [1.0,1.0,1.0,0.9,0.8,0.7,0.6,0.6,0.7,0.8,0.9,1.0],
    "residential": [1.0,1.0,0.9,0.8,0.6,0.5,0.4,0.4,0.5,0.7,0.9,1.0],
    "park":        [1.0,0.9,0.8,0.6,0.4,0.3,0.3,0.3,0.4,0.6,0.8,0.9],
}
TARIFF_RS_KWH = 8.5
CO2_KG_KWH = 0.71
CONTROLLER_RS = 4500

def nightly_kwh(count, watts, profile):
    return count * watts / 1000 * sum(PROFILES[profile])

def main():
    total_old = total_new = total_lamps = 0
    print(f"{'Zone':<18}{'Lamps':>7}{'Full kWh':>10}{'Dimmed':>9}{'Saved':>8}")
    for name, count, watts, profile in ZONES:
        full = count * watts / 1000 * 12
        dim = nightly_kwh(count, watts, profile)
        total_old += full; total_new += dim; total_lamps += count
        print(f"{name:<18}{count:>7}{full:>10.0f}{dim:>9.0f}{(1-dim/full)*100:>7.1f}%")
    saved_night = total_old - total_new
    saved_year = saved_night * 365
    print(f"\nNightly: {total_old:.0f} -> {total_new:.0f} kWh (save {saved_night:.0f} kWh, "
          f"{saved_night/total_old*100:.1f}%)")
    print(f"Yearly saving: {saved_year:,.0f} kWh = Rs {saved_year*TARIFF_RS_KWH:,.0f} "
          f"and {saved_year*CO2_KG_KWH/1000:.1f} tonnes CO2")
    capex = total_lamps * CONTROLLER_RS
    payback = capex / (saved_year * TARIFF_RS_KWH)
    print(f"Smart controllers: {total_lamps} lamps x Rs {CONTROLLER_RS} = Rs {capex:,.0f}")
    print(f"Simple payback: {payback:.1f} years (energy only, before maintenance savings)")

if __name__ == "__main__":
    main()
