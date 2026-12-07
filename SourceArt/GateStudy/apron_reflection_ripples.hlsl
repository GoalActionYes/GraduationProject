// World-anchored, small slopes on the deep part of the rain pockets.
float2 acrossRipples = float2(.86, -.51);
float2 brokenRipples = float2(.66, .75);
float phase = dot(P.xy, acrossRipples) * .46;
float breakupPhase = dot(P.xy, brokenRipples) * .18;
float stableSample = 1. - smoothstep(.19, .78, fwidth(phase));
float wetEnough = smoothstep(.09, .46, FilmDepth) * smoothstep(.04, .31, BankDistance);
float2 slope = acrossRipples * sin(phase + .53 * sin(breakupPhase));
slope += brokenRipples * (.31 * sin(breakupPhase + phase * .53));
slope *= max(0., ApronRippleAmplitude) * wetEnough * stableSample;
R = normalize(R + float3(slope.x, slope.y, 0.));
