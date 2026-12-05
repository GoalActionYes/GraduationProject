float3 prior = clay*(1.-saturate(Crazing*M.b)*lerp(.70,.53,CeladonBodyBlend));
float luminance = dot(clay,float3(.2126,.7152,.0722));
float3 stoneware = lerp(luminance.xxx,clay,.56)*float3(1.04,1.,.886)*CeladonFiredValue;
float network = smoothstep(.105,.67,M.b);
float firingVariation = lerp(.94,1.041,smoothstep(.27,.76,M.g));
float3 glazeBody = stoneware*firingVariation*(1.-saturate(Crazing*network)*.64);
return lerp(prior,glazeBody,saturate(CeladonKilnMatte));
