// Lower clouds pass through an irregular opening above the wooded horizon.
float bands = .54*sin(dot(d,float3(28.,78.,171.))+.78*sin(dot(d,float3(0.,-24.,41.))));
bands += .30*sin(dot(d,float3(52.,-125.,272.))+1.07*cos(dot(d,float3(0.,40.,-63.))));
bands += .14*cos(dot(d,float3(103.,201.,367.)));
float cloudCover = smoothstep(-.57,.63,bands);
float opening = (1.-smoothstep(.072,.16,abs(d.y)))*smoothstep(.91,.993,d.x);
opening *= smoothstep(-.014,.014,d.z)*(1.-smoothstep(.102,.133,d.z));
float3 skyTint = lerp(float3(1.,1.,1.),float3(.77,1.,1.35),saturate(WoodlandSkyCool));
float cloudBrightness = lerp(.79,1.21,cloudCover);
return prior * lerp(float3(1.,1.,1.), skyTint * cloudBrightness, saturate(WoodlandCloudMix * opening));
