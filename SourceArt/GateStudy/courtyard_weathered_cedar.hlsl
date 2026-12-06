// The original scan supplies grain and knots. Stretch broader weathering along each timber.
float along = dot(Position, TimberAxis);
float across = dot(Position, float3(.46, .61, .78) * (1. - TimberAxis));
float band = sin(across * .043 + sin(along * .008) * 1.25);
float streak = sin(across * .113 - along * .006 + sin(across * .027) * 1.6);
float erosion = smoothstep(-.43, .79, band * .68 + streak * .32);
float luminance = dot(Scan, float3(.2126, .7152, .0722));
float3 faded = lerp(Scan, luminance * float3(1.07, 1.01, .91), .63 + erosion * .17);
float tone = lerp(.63, .90, erosion);
return lerp(Scan, faded * tone, saturate(CedarWeathering)) * CedarTone;
