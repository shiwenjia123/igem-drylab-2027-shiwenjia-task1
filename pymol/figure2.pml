reinitialize
load docking/receptor.pdb, protein
load docking/ligand_crystal_bonded.sdf, crystal
load docking/pose1_named.pdb, predicted
hide everything
bg_color white
set ray_opaque_background, on
set antialias, 2
set orthoscopic, on
set_color slate, [0.32, 0.43, 0.49]
set_color gold, [0.92, 0.46, 0.15]
set_color teal, [0.08, 0.52, 0.56]
show cartoon, protein
color slate, protein
set cartoon_transparency, 0.78, protein
show sticks, crystal or predicted
color gold, crystal
color teal, predicted
set stick_radius, 0.20
hide sticks, hydro
orient crystal
zoom crystal, 6
ray 2400,1800
png figures/figure2_superposition.png, dpi=300

