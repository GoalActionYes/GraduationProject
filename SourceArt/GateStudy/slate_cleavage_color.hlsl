float nearStone = (1. - smoothstep(1710., 2080., P.x));
float grain = (Relief.b - 128. / 255.) * 2.;
return Base * (1. + SlateCleavage * nearStone * (.10 + .19 * grain));
