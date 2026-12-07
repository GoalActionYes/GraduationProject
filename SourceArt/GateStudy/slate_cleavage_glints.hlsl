// The same height gradients bend the reflected opening across damp stone faces.
float cleavage = SlateCleavage * (1. - smoothstep(1710., 2080., P.x));
float2 chipSlope = (SlateCleavageScan.rg - 128. / 255.) * 2.;
float chipHeight = (SlateCleavageScan.b - 128. / 255.) * 2.;
float tiltToSky = dot(chipSlope, slopeToLight) * .62
                + dot(mineralSlope, float2(.42, .83)) * .79;
float broadOpening = exp(-pow((filmCross + 48.) / 126., 2.));
float onScreen = 1. - smoothstep(.45, 2.4, screenFoot / 6.7);
float mica = smoothstep(.08, .30, tiltToSky + .28 * chipHeight);
float notches = smoothstep(.04, .25, -tiltToSky);
float litChip = cleavage * sheet * broadOpening * slabEdge
              * lerp(.21, .92, Wet) * onScreen;
pooledSpark *= 1. - .20 * saturate(litChip) * notches;
pooledSpark += float3(.94, .92, .87) * (3.4 * litChip * mica);
