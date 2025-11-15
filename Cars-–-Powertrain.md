**Effects of altitude modeled for engine power and aerodynamics (enabled by default for extended physics)**

---

**Engine response delay (how long the engine takes to respond to an input)**

*engine.ini*

```ini
[ENGINE_DATA]
RESPONSE_TIME=0.03 ; delay of response in seconds
```

---

**More accurate fuel consumption system. Fuel consumption parameter in car.ini now ignored (can be removed).**  
Example implementation:

*engine.ini* — Note: only supplementary, Kunos parameters still required.

```ini
[ENGINE_DATA]    ; Kunos section
MECHANICAL_EFFICIENCY=0.85 ; %/100 - should match your "drivetrain losses" multiplier (note: only used for fuel calculations at the moment)
IDLE_THROTTLE=0.04    ; %/100 - how much throttle is used to achieve idle (note: only used for fuel calculations at the moment)
IDLE_CUTOFF=1800    ; rpm at which idle throttle ceases (note: only used for fuel calculations at the moment - suggested to use idle rpm + 100 for most cars - for some race cars, idle throttle never cuts out, so the cutoff should be greater than the rev limit)
```

Pick between one of the following options depending on your preference/the data you have available — option 1 is advised if you have no fuel-flow data (as its parameters are easier to source).  
The LUT parameters do not need to be used — if they are commented out, the values default to the constants.  
You must include a constant OR a LUT for each parameter.

- **Option 1 (thermal efficiency):**

```ini
[FUEL_CONSUMPTION]    ; new section
THERMAL_EFFICIENCY_LUT=therm_eff.lut    ; torque_ratio|engine thermal efficiency (%/100) — torque ratio = current engine torque / maximum engine torque
THERMAL_EFFICIENCY=0.35 ; %/100 — constant if LUT is not present
FUEL_LHV=43 ; fuel lower heating value — MJ/kg
TURBO_EFFICIENCY=0.8    ; optional — turbo efficiency at converting fuel into power
LOG_FUEL_FLOW=0    ; if 1, logs fuel flow — WARNING: large logs
```

- **Option 2 (fuel flow):**

```ini
[FUEL_CONSUMPTION]
MAX_FUEL_FLOW_LUT=max_flow.lut    ; rpm | maximum fuel flow (kg/hour)
MAX_FUEL_FLOW=100 ; kg/hr — constant if LUT is not present
LOG_FUEL_FLOW=0
```

---

**Engine Maps — multiplier for torque based on RPM per map**  
Example implementation:

*engine.ini*

```ini
[MAP]
DEFAULT=0    ; default map index
MAP_0=engine_map0.lut    ; rpm|torque_multiplier
MAP_1=engine_map1.lut    ; additional maps allowed
```

*setup.ini*

```ini
[ENGINE_MAPS]
SHOW_CLICKS=0
TAB=GENERIC
NAME=Engine Map
LUT=engine_map_setup.lut    ; format: name|index — can also use direct indexing, ensure indexes match MAP_ entries
POS_X=0.5
POS_Y=3
HELP=NULL
```
---
### Extended clutch damage

With 0.1.76 it’s now possible to get additional clutch damage from high torque. New options are set in `drivetrain.ini`, next to existing damage option:

```ini
[DAMAGE]
TORQUE_THRESHOLD =         ; uses torque produced by the engine
TORQUE_DAMAGE_K =          ; intensity multiplier, similar to existing DAMAGE_K
ENGINE_TORQUE_THRESHOLD =  ; uses total drivetrain torque 
ENGINE_TORQUE_DAMAGE_K =
CLUTCH_TORQUE_THRESHOLD =  ; uses clutch torque
CLUTCH_TORQUE_DAMAGE_K = 
```
