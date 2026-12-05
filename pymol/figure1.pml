reinitialize
load docking/receptor.pdb, protein
load docking/ligand_crystal_bonded.sdf, crystal
hide everything
bg_color white
set ray_opaque_background, on
set antialias, 2
set orthoscopic, on
set cartoon_fancy_helices, 1
set cartoon_smooth_loops, 1
set_color deepblue, [0.18, 0.32, 0.42]
set_color gold, [0.92, 0.46, 0.15]
color deepblue, protein
show cartoon, protein
set cartoon_transparency, 0.15, protein
show sticks, crystal
color gold, crystal and elem C
color red, crystal and elem O
color blue, crystal and elem N
set stick_radius, 0.24, crystal
show spheres, crystal
set sphere_scale, 0.25, crystal
orient protein
zoom protein, 3
ray 2400,1800
png figures/figure1_overview.png, dpi=300
