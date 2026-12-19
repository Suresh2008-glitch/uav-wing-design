# uav-wing-design
Concept wing design for a small electric fixed-wing UAV (internship project).

## Files
- uav_wing.py: Week 2, compares NACA 2412, NACA 4412 and Clark Y.
- sizing_check.py: Week 3, sizing and validation against published data.
- final_sizing.py: Week 4, final wing sizing for the Week 1 requirements.
- Suresh_K_Final_Presentation.pptx: Week 4 presentation slides.

## How to run
1. Install Python and matplotlib (python -m pip install matplotlib).
2. Run: python final_sizing.py
3. Change the inputs at the top of the file (speed, span, chord, weight).

## Result
Recommended airfoil: NACA 4412. Wing 1.8 m span, 0.33 m chord.

## Note
The take-off weight (3 kg) and CLmax are assumptions. Drag, stall and
endurance are not yet checked.
