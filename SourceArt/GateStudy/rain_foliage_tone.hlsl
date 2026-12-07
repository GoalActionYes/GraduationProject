float luma = dot(Base, float3(.2126, .7152, .0722));
float greenBias = saturate((Base.g - max(Base.r, Base.b)) / max(luma, .008));
float strength = saturate(RainFoliageTone);
float blend = strength * greenBias;
float3 olive = lerp(Base, luma * float3(1.02, .97, .74), .68);
float value = lerp(1., .43, strength * smoothstep(.04, .24, greenBias));
return lerp(Base, olive, blend) * value;
