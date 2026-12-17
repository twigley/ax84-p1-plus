# AX84 P1 Mods

KiCad schematic for a modified AX84 P1 valve (tube) guitar amplifier.
Schematic revision: `11m`.

## Design

- Preamp: 12AX7A valves
- Power stage: EL84 valves
- Transformers: Hammond 269EX power transformer and an OT-5SE output transformer with 4 ohm / 8 ohm taps
- Power supply: 1N4007 rectifier diodes, 47uF/350V reservoir capacitors, fuses and a power connector
- Controls: 1MEG log pots (including a master volume), plus switches for the mods (tone bypass and others)
- Connections: two 1/4" phone jacks

The sheet is annotated "AX84 P1+", with "Mod", "Master Volume" and "Tone Bypass" sections.

## Files

| File | Purpose |
| --- | --- |
| `ax84.kicad_pro` | KiCad project file |
| `ax84.kicad_sch` | Schematic |
| `ax84.pdf` | PDF export of the schematic |


## Opening

Open `ax84.kicad_pro` in KiCad 9 or later and use the schematic editor from there.

## Safety

This design includes high-voltage supplies (the capacitors are rated at 350V).
Mains and B+ voltages can kill. Only build and test it if you know how to work
safely with valve amplifiers: discharge the capacitors before touching
anything, and fuse the mains input.

## Status

Work in progress. Check the schematic against the original AX84 P1 design
before building it.
