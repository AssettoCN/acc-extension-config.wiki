### Alternative ways of applying torque to suspension (fix for Kunos bug that caused inaccuracies with anti-effects geometry)

*suspensions.ini*

```ini
[_EXTENSION]
TORQUE_MODE_EX=0 ; options: 0, 1, 2 --- 0 is default, 1 is broken, 2 recommended
```

---

### Fix for progressive spring rates (Kunos bug)

*suspensions.ini*

```ini
[_EXTENSION]
FIX_PROGRESSIVE_RATE=1
```

---

### New double-wishbone suspension extension (including input for motion ratio lookup tables, bumpstop lookup tables, progressive rate fix, with more to come)
Example implementation:

*suspensions.ini*

```ini
[_EXTENSION]
USE_DWB2=1

[FRONT]
MOTION_RATIO=motion_ratio_f.lut    ;motion ratio lookup table (deflection from zero-point|motion ratio)
BUMP_STOP_LUT=bsf.lut    ;deflection|force - setup adjustments to come - *note:* legacy implementation. See further down the page for the current implementation.

[HEAVE_FRONT]
MOTION_RATIO=motion_ratio_hf.lut
BUMP_STOP_LUT=bshf.lut

[REAR]
MOTION_RATIO=motion_ratio_r.lut
BUMP_STOP_LUT=bsr.lut

[HEAVE_REAR]
MOTION_RATIO=motion_ratio_hr.lut
BUMP_STOP_LUT=bshr.lut
```

---

### New labeled spring adjustments for cars using DWB2
Example implementation:
note: *suspensions.ini* format does not change.
*setup.ini*

```ini
[SPRING_LF] ; LF, RF, RR, LR - replaces old SPRING_RATE_LF entry
SHOW_CLICKS=0
TAB=SUSPENSIONS
NAME=Spring Rate LF
LUT=suspension_springs.lut ; format: name|rate
POS_X=0
POS_Y=1
HELP=HELP_LF_WHEELRATE ; same as vanilla AC options, for now..
DISPLAY_VALUE_IN_BRACKETS=1 ; 1 - displays value in brackets next to name in setup window.
```

---

### Added anti-roll bar motion ratios

---

### New labeled anti-roll bar adjustments for extended cars
Example implementation:

*suspensions.ini*

```ini
[ARB]
EXTEND=1 ; required to enable extended ARBs
FRONT_MOTION_RATIO=1.0
FRONT=100000 ; Front anti-roll bar stifness in N/m
REAR_MOTION_RATIO=1.0
REAR=10000 ; Rear anti-roll bar stifness in N/m
```

**note:** setup.ini entries not required for motion ratios to function, but the EXTEND line under [ARB] is.

*setup.ini*

```ini
[ARB_F] ; F, R - replaces old vanilla AC entry
SHOW_CLICKS=0
TAB=SUSPENSIONS
NAME=ARB Front
LUT=suspension_arb_front.lut ; format: name|rate
POS_X=0.5
POS_Y=0
HELP=HELP_FRONT_ARB ; same as vanilla AC options, for now...
DISPLAY_VALUE_IN_BRACKETS=0 ; 1 - displays value in brackets next to name in setup window.
```

---

### Steering ratio setup adjustments** (note breaks AI and animations, so not recommended)
#### Broken/unsupported as of May 2022

Example implementation:

*setup.ini*

```ini
[STEERING_RATIO]
SHOW_CLICKS=0
TAB=SUSPENSIONS ; desired tab
NAME=Steering Ratio
LUT=suspension_steer.lut ; format: display_name|ratio
POS_X=0.5
POS_Y=4
HELP=NULL ; no suitable option at the moment
DISPLAY_VALUE_IN_BRACKETS=1 ; 1 - displays value in brackets next to name in setup window.
```

---

### Adjustable double wishbone suspension geometry (requires DWB2)
Example implementation:

*setup.ini*

```ini
[FRONT_GEOMETRY]
SHOW_CLICKS=0
TAB=SUSPENSIONS
NAME=Front Geometry
LUT=suspensions_setup_front_geometry.lut    ; name|index
GEO_0=suspensions_front_1.ini    ; ini file with the changed items (options: hub_mass and all pickup points) - same format as suspensions.ini - only modified items are required (if values are not present, it will load from the suspensions.ini)
GEO_1=suspensions_front_2.ini
DEFAULT=0    ; default GEO_ index to load
POS_X=0.5
POS_Y=3
HELP=NULL ; not available currently

[REAR_GEOMETRY]
SHOW_CLICKS=0
TAB=SUSPENSIONS
NAME=Rear Geometry
LUT=suspensions_setup_rear_geometry.lut
GEO_0=suspensions_rear_1.ini
GEO_1=suspensions_rear_2.ini
DEFAULT=0;
POS_X=0.5
POS_Y=4
HELP=NULL
```

---

### Damper Lookup tables for cars using DWB2 suspension (Note motion ratio will be applied to dampers)
Example implementation:

*suspensions.ini*

```ini
[_EXTENSION]
DAMPER_LUTS=1    ; currently required
```

*dampers.ini* Note: New File

```ini
[HEADER]
ENABLE=1 ; 0 to disable

[FRONT]
BUMP_SLOW_0=damp_bump_slowf_0.lut   ;format: speed (m/s) | force (Newtons - sign does not matter).
BUMP_SLOW_4=damp_bump_slowf_4.lut
BUMP_SLOW_9=damp_bump_slowf_9.lut    ; note: you must at least have a lut for your first and final adjustment (if not adjustable, you only need the _0 entry). Linear interpolation between surrounding entries will be done for entries that are not present (1-3 and 5-8 in this example).
REBOUND_SLOW_0=damp_reb_slowf_0.lut
REBOUND_SLOW_4=damp_reb_slowf_4.lut
REBOUND_SLOW_9=damp_reb_slowf_9.lut
BUMP_FAST_0=damp_bump_fastf_0.lut
REBOUND_FAST_0=damp_reb_fastf_0.lut
```

*setup.ini*

```ini
[DAMPER_BUMP_LF]    ; the names are the same as Kunos entries except DAMP has been replaced by DAMPER
SHOW_CLICKS=2
TAB=DAMPERS
NAME=Bump
MIN=0    ; minimum setting
MAX=11    ; maximum setting
STEP=1
DEFAULT=7   ; default setting
POS_X=0
POS_Y=0
HELP=HELP_LF_DAMPER_BUMP
```

---

### Bump stop/rubber lookup tables for cars using DWB2 suspension (added circa v1.74)

Note: For heave elements, extra functionality is added. You can use the old packer rate as a 3rd spring and the new bumpstop rate as a bump rubber, both with associated gaps. The gaps for each are at the ground (i.e. when the car is at static deflection). Packer range is used as the bumpstop gap for the corner springs, and it works the same as in vanilla AC.

Further note: Old implementation of bumpstop lookup tables still works.

Example implementation:

*suspensions.ini*
```ini
[_EXTENSION]
SEPARATE_BSH_GAPS=1 ; if 0 or line not present, bumpstop_gap = packer_range

[HEAVE_FRONT]
BUMPSTOP_GAP=0.1 ; gap in meters to bumpstop under static loading

[HEAVE_REAR]
BUMPSTOP_GAP=0.1 ; gap in meters to bumpstop under static loading
```

*bumpstops.ini* Note: New File
```ini
[HEADER]
ENABLE=1

[FRONT]
DEFAULT=0 ; default index/choice of bump rubber
STACK=1 ; number of rubbers stacked

[REAR]
DEFAULT=0
STACK=2

[FRONT_HEAVE]
DEFAULT=0
STACK=2

[REAR_HEAVE]
DEFAULT=1
STACK=3

[FRONT_0] ;can have as many as needed
LUT=filename.lut ; deflection in meters|force in newtons
[FRONT_1]
LUT=filename.lut

[REAR_0]
LUT=filename.lut
[REAR_1]
LUT=filename.lut

[FRONT_HEAVE_0]
LUT=filename.lut
[FRONT_HEAVE_1]
LUT=filename.lut

[REAR_HEAVE_0]
LUT=filename.lut
[REAR_HEAVE_1]
LUT=filename.lut
```

*setup.ini*

```ini
[BUMPSTOP_HF] ; HF, HR
SHOW_CLICKS=0
TAB=SUSPENSION HEAVE
NAME=Bump Rubber F
LUT=bs_setup.lut ; can use this to assign names to each rubber. Format: Name|index
POS_X=1
POS_Y=0
HELP=HELP_HR_WHEELRATE

[BUMPSTOP_GAP_HF] ; HF, HR
SHOW_CLICKS=0
TAB=SUSPENSION HEAVE
NAME=Bump Rubber Gap
MIN=0
MAX=100
STEP=1
POS_X=1
POS_Y=1
HELP=HELP_HF_TRAVEL_RANGE

[BUMPSTOP_NUM_HF] ; HF, HR
SHOW_CLICKS=0
TAB=SUSPENSION HEAVE
NAME=Bump Rubber Stack
MIN=1
MAX=3
STEP=1
POS_X=0.5
POS_Y=2
HELP=Null

[BUMPSTOP_LF] ; LF, RF, LR, RR
SHOW_CLICKS=0
TAB=SUSPENSION ADV.
NAME=Bump Rubber LF
LUT=bs_setup.lut
POS_X=0
POS_Y=0
HELP=HELP_LF_BUMP_STOP_RATE

[BUMPSTOP_NUM_LF] ; LF, RF, LR, RR
SHOW_CLICKS=0
TAB=SUSPENSION ADV.
NAME=Rubber Stack LF
MIN=1
MAX=3
STEP=1
POS_X=0
POS_Y=1
HELP=Null

[PACKER_RANGE_LF] ; LF, RF, LR, RR - same as in vanilla
SHOW_CLICKS=0
TAB=SUSPENSION ADV.
NAME=Bump Rubber Gap LF
MIN=0
MAX=50
STEP=1
POS_X=0
POS_Y=2
HELP=HELP_LF_TRAVEL_RANGE
```

---

### New "cosmic" suspension type (allows for custom definition of suspension not otherwise available in AC)

*suspensions.ini*

Example implementation (note: may not load in-game if copy and pasted directly, it is simply to show the parameters):
```ini
[REAR] ;or front
TYPE=COSMIC
RIM_OFFSET=0.00 ;same as KS
BASEY=0.0	 ; Distance of CG from the center of the wheel in meters. Rear Wheel Radius+BASEY=Rear CoG Actual CG height =(FWR+FBasey)+(RWR+Rbasey))/CG_LOCATION% ;same as KS
TRACK=1.5 ;same as KS
HUB_MASS=50 ;same as KS *but see notes below
TOE_OUT=0.0004 ;nearly same as KS (increases length of tie rod instead of moving it)
STATIC_CAMBER=-1.7 ;same as KS

BODY_0_NAME=ROCKER ;rigid bodies can be defined starting from #0. Pre-existing bodies include HUB_L, HUB_R, and CHASSIS.
BODY_0_MASS=0.2 ;mass of body in kg
BODY_0_INERTIA=0.1, 0.05, 0.1 ;inertia box of body - not particularly necessary for most applications
BODY_0_POS=0.6, 0.1, 0.1 ;typically best to put this at the body's center of mass. Coordinates are relative to the wheel.
BODY_0_MIRROR=1 ;0 to disable mirroring to the other side of the car laterally

BODY_1_NAME=T_BAR
BODY_1_MASS=0.1 ;mass doesn't necessarily have to match real component, sometimes it's better to have lighter/heavier parts for solver stability. If the part is unsprung, it is good practice to remove it from HUB_MASS in the proportion that makes sense (e.g. a wishbone would have approximately 50% of its mass removed from HUB_MASS. This is done to ensure that the unsprung mass of the car stays accurate to the desired value)
BODY_1_INERTIA=0.0, 0.0, 0.0
BODY_1_POS=0.8, 0.2, 0.4

;BODY_2_NAME=CHASSIS2 
;BODY_2_MASS=500 ; all masses automatically adjust CHASSIS mass to ensure car.ini mass is obeyed			
;BODY_2_INERTIA=1,1,1
;BODY_2_CARPOS=0,0.0,0 ; carpos is in the car reference frame, in this case, the body is being placed at the car's origin (sprung CoG)
;ENGINE_TORQUE_BODY=CHASSIS2 ; this line tells the solver which body that reaction torque from the engine/wheels should get applied to. Useful and necessary for live axle designs, etc.

HJ0=ROCKER_HINGE ; hinge joints can be used for many different things, in this case, as a rocker arm hinge
HJ0_BODY_B=ROCKER ; if BODY_A is not listed, it is assumed to be CHASSIS, and if BODY_B is not listed, it is assumed to be HUB_L. This is true for all joint types
HJ0_POS0=0.6, 0, 1 ;POS_A and POS_B will alternatively work in CSP v1.81 and later. Position relative to wheel (same as KS)
HJ0_POS1=0.6, 0.1, 1
PARITY=-1 ;-1 means mirrored left and right, 0 means left only, 1 means right only

;HJ1=CHASSIS_HINGE ;you can use hinges to create a rudimentary version of chassis flex by connecting the main chassis and sub chassis bodies with a torsion bar (shown later)
;HJ1_BODY_B=CHASSIS2 
;HJ1_CARPOS0=0, 0, 1.5
;HJ1_CARPOS1=0, 0, -1.5

DJ0=WB_BOTTOM_FRONT ;distance joints are what is used by e.g. DWB suspension in AC
;DJ0_BODY_A=CHASSIS2
DJ0_POS0=0.6, -0.1, 0.4
DJ0_POS1=0.05, -0.1, 0.0 ;if creating a wishbone (as shown here), make sure that its hub coordinates are shared or the solver will have issues
DJ1=WB_BOTTOM_REAR
;DJ1_BODY_A=CHASSIS2
DJ1_POS0=0.6, -0.1, -0.1
DJ1_POS1=0.05, -0.1, 0.0
DJ1_KP=0 ; indicate that this joint is kingpin bottom - used for steering axis

DJ2=WB_TOP_FRONT
;DJ2_BODY_A=CHASSIS2
DJ2_POS0=0.5, 0.0, 0.3
DJ2_POS1=0.1, 0.05, 0.1
DJ3=WB_TOP_REAR
;DJ3_BODY_A=CHASSIS2
DJ3_POS0=0.6, 0.0, 0.1
DJ3_POS1=0.1, 0.05, 0.1
DJ3_KP=1 ; indicate that this joint is kingpin top - used for steering axis

STEER_JOINT_0=STEER_LINK ;tie rods
;STEER_JOINT_0_BODY_A=CHASSIS2
STEER_JOINT_0_POS0=0.7, 0.0, -0.2 ;car side (body A is chassis in this case). POS_A & POS_B will work in 1.81
STEER_JOINT_0_POS1=0.05, 0.0, -0.2 ;tire side (body B is the hub)

DJ4=PUSHROD ;distance joint being used as a pushrod from the hub to the rocker
DJ4_BODY_A=ROCKER
DJ4_POS0=0.6, 0.1, 0.05 ;rocker side
DJ4_POS1=0.1, -0.2, 0.1 ;wheel side
DJ4_LENGTH_OFFSET = 0.0 ; default length adjustment - in this case, the pushrod will be used to adjust ride height, so this is somewhat analogous to "rod_length" in vanilla suspension types. Most suspension, however, will use spring preload for this instead.

DJ5=T_BAR_ROD
DJ5_BODY_A=ROCKER
DJ5_BODY_B=T_BAR
DJ5_POS0=0.7, 0.1, 0.1 ;rocker side
DJ5_POS1=0.7, 0.2, 0.4 ;t-bar side

DJ6=ARB_CONSTRAINT1 ; these distance joints are recreating a relatively complicated ARB/3rd spring linkage
;DJ6_BODY_A=CHASSIS2
DJ6_BODY_B=T_BAR
DJ6_POS0=0.5, 0.0, 0.4 ;chassis side
DJ6_POS1=0.8, 0.2, 0.4 ;t-bar side
DJ6_PARITY=-1

J0=T_BAR_BJ ;ball joints can be used to connect rigid bodies together to only allow for rotational degrees of freedom
;J0_BODY_A=CHASSIS2
J0_BODY_B=T_BAR
J0_POS=0.8, 0.0, 0.4
J0_PARITY=0  ;intentionally not mirrored as there is only one of these parts on the car

;[REAR_TORSION_0] ;torsion bars can be used for chassis flex
;RATE=30000 ;Nm/deg
;PRELOAD=0 ;Nm of preload to apply to hinge
;HINGE=CHASSIS_HINGE ;hinge that torsion bar is attached to

[REAR_COILOVER_0] ;a coilover being used as a corner damper
PULL_FORCE=0			;1 for pull spring/damper
INSTALL_RATE=4000000		;installation stiffness of the coilover assembly, N/m
RATE=200000			;N/m
;BODY_A=CHASSIS2                ;CHASSIS by default
BODY_B=ROCKER                   ;HUB_L by default
PRELOAD=0.0			;meters
PRELOAD_FORCE=2400		;N - this can be used in cases where spring length is desired to always be the same at static ride height, regardless of the spring used. In this case, the car is using a pushrod for ride height and it is desired that the dampers stay at "design" length, so preload force is used.
POS0=0.5, 0.1, 0.5	        ;POS_A and POS_B in 1.81+
POS1=0.7, 0.1, 0.1
MIN_LENGTH=0.3		;minimum length of the damper (where it hits the hard stops and limits suspension travel)
MAX_LENGTH=0.5		;maximum length of the damper
END_RATE=1000000		;spring rate of hard stops
END_VTAPER=0.02			;velocity at which rate tapers off in rebound
END_VMAX=0.10			;velocity where end limit adds 0 force in rebound (these parameters help with energy loss to avoid bouncing after crash landings)
BUMPSTOP_GAP=0.035              ;the gap to the bumpstop (when suspension is at the design length of the damper - ie sqrt((pos0-pos1)^2))
ELECT_LOG=CORNER                ;CORNER or HEAVE ; only use this once per axle, it designates that the coilover travel should be logged to certain channels as the designated corner/heave damper travel for the axle

[REAR_COILOVER_1] ;heave damper
PULL_FORCE=1			;pull spring/damper
INSTALL_RATE=5000000		;N/m
RATE=0				;N/m - no spring in this case, only bump stops
;BODY_A=CHASSIS2
BODY_B=T_BAR
PRELOAD=0.0			;meters
PRELOAD_FORCE=0			;N - no preload of any kind shown here as the rest of the suspension is taking care of that (it also wouldn't work as there's no spring on this coilover)
POS0=0.8, 0.1, 0.1 	        ;chassis (body A)
POS1=0.8, 0.2, 0.4	        ;t-bar
MIN_LENGTH=0.2		
MAX_LENGTH=0.4
END_RATE=1000000			
END_VTAPER=0.02	
END_VMAX=0.10
BUMPSTOP_GAP=0.020
PARITY=0                        ;not mirrored as there's only one heave spring
ELECT_LOG=HEAVE
FLIP_PRELOAD=1 ;this can flip the sign of the preload and bumpstop gaps in the setup menu so that they stay positive (recommended for a pull-damper)

;[REAR_SPRING_0] ;simple springs can also be added
;PULL_FORCE=1
;POS0=0.7, 0.1, 0.1 	;chassis (body A)
;POS1=0.7, 0.2, 0.4	;t-bar
;BODY_A=ROCKER
;BODY_B=T_BAR
;RATE=1

;[FRONT_DAMPER_0]  ;as well as simple dampers
;DAMP_BUMP=5000                       ;N sec/m
;DAMP_FAST_BUMP=1000
;DAMP_FAST_BUMPTHRESHOLD=0.05
;DAMP_REBOUND=10000
;DAMP_FAST_REBOUND=2000
;DAMP_FAST_REBOUNDTHRESHOLD=0.10
;BODY_A=CHASSIS
;BODY_B=HUB_L
;POS0=0.3,0.5,0
;POS1=0.3,0.0,0
;MIN_LENGTH=0.355        ; suspension travel is limited by this
;MAX_LENGTH=0.575
;END_RATE=1000000
;END_VTAPER=0.02
;END_VMAX=0.10
```
```