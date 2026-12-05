reinitialize
load docking/receptor.pdb, protein
load docking/ligand_crystal_bonded.sdf, crystal
hide everything
bg_color white
set ray_opaque_background, on
set antialias, 2
set orthoscopic, on
set_color slate, [0.42, 0.52, 0.57]
set_color gold, [0.92, 0.46, 0.15]
set_color plum, [0.43, 0.28, 0.44]
set_color teal, [0.08, 0.52, 0.56]
show cartoon, protein
color slate, protein
set cartoon_transparency, 0.78, protein
show sticks, crystal
color gold, crystal and elem C
color red, crystal and elem O
color blue, crystal and elem N
select keyres, protein and resi 86+286+295+337
show sticks, keyres
color plum, keyres and elem C
color red, keyres and elem O
color blue, keyres and elem N
set stick_radius, 0.15, keyres
set stick_radius, 0.23, crystal
label (keyres and name CA), "%s %s" % (resn,resi)
set label_color, black
set label_size, 16
set label_outline_color, white
set label_position, [1.5,1.5,0]
set label_position, [-4.0, 1.5, 0], (keyres and resi 286 and name CA)
set label_position, [-4.0, -2.0, 0], (keyres and resi 295 and name CA)
set label_position, [3.0, -2.0, 0], (keyres and resi 337 and name CA)
distance possible_hbond, (protein and resi 295 and name N), (crystal and elem O and id 24)
set dash_color, teal
set dash_width, 4
set label_size, 18, possible_hbond
hide sticks, hydro
orient crystal
zoom (crystal or keyres), 4
ray 2400,1800
png figures/figure3_pocket.png, dpi=300


