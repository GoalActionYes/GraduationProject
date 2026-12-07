// A darker slate body gives the narrow wet reflection room to read.
float foreground = 1. - smoothstep(1640., 1835., P.x);
float exposedPath = 1. - smoothstep(112., 240., abs(P.y - 15.));
float bodyDensity = saturate(SlateForegroundDensity) * foreground * exposedPath;
return SlateColor * lerp(1., .51, bodyDensity);
