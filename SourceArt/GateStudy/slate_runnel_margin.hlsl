float2 uv=(Position.xy-float2(1420.,48.))/float2(1060.,262.);
float2 margin=min(uv,1.-uv);
float inside=step(0.,min(margin.x,margin.y));
float3 shore=Texture2DSample(Mask,MaskSampler,saturate(uv)).rgb;
return shore*inside*saturate(Amount);
