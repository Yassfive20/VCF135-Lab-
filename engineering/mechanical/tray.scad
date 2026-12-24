// Open bench holder for 34 x 26 mm signal board ONLY, mm.
// Rails support bare margins. Slide in from +X. Keep dry.
board=[34,26,1.6]; gap=0.35; ledge=1.1; wall=2;
w=board.y+2*gap; l=board.x+gap; z=6;
module rail(){
  cube([l,wall,z+board.z+gap+1]);
  translate([0,wall,0]) cube([l,ledge+gap,z]);
  translate([0,wall,z+board.z+gap]) cube([l,ledge+gap,1]);
}
union(){
 cube([l,w+2*wall,2]);
 rail();
 translate([0,w+2*wall,0])mirror([0,1,0])rail();
 translate([-wall,0,0])cube([wall,w+2*wall,z+1]);
}
