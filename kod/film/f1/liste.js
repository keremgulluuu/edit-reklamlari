for(const s of (Q.get('s')||'s01,s02,s03,s04,s05,s06,s07,s08').split(','))document.write(`<script src="/kod/film/f1/${s}.js"></script>`);
// geçişler (motor.js/GEC)
GEC.s03={cik:'s02',a:711,b:734,tip:'daire',cx:1300,cy:540,renk:['#C4007A','#C6F748']};
GEC.s04={cik:'s03',a:1671,b:1694,tip:'daire',cx:960,cy:560,renk:['#F019B0','#C6F748']};
GEC.s05a={cik:'s04d',a:2633,b:2656,tip:'daire',cx:960,cy:540,renk:['#F019B0','#C6F748']};
GEC.s06a={cik:'s05d',a:3591,b:3614,tip:'yon',dy:1,renk:['#F019B0','#FF8FD6']};
GEC.s06b={cik:'s06a',a:3831,b:3854,tip:'yon',dx:1,renk:['#C6F748','#C4007A']};
GEC.s06c={cik:'s06b',a:4071,b:4094,tip:'daire',cx:330,cy:580,renk:['#C6F748','#FF8FD6']};
GEC.s06d={cik:'s06c',a:4311,b:4334,tip:'yon',dx:1,renk:['#F019B0','#FF8FD6']};
GEC.s07={cik:'s06d',a:4551,b:4574,tip:'yon',dy:-1,renk:['#C4007A','#FF8FD6']};
GEC.s08={cik:'s07',a:5031,b:5054,tip:'yon',dy:-1,renk:['#C6F748','#F019B0']};
