struct CourtyardCloudNoise
{
    float hash(float3 p)
    {
        float3 q = frac(p * float3(.1031, .1030, .0973));
        q += dot(q, q.yzx + 33.33);
        return frac((q.x + q.y) * q.z);
    }

    float sample(float3 p)
    {
        float3 cell = floor(p);
        float3 f = frac(p);
        f *= f * (3. - 2. * f);
        float4 lower = float4(hash(cell), hash(cell + float3(1, 0, 0)),
                              hash(cell + float3(0, 1, 0)), hash(cell + float3(1, 1, 0)));
        float4 upper = float4(hash(cell + float3(0, 0, 1)), hash(cell + float3(1, 0, 1)),
                              hash(cell + float3(0, 1, 1)), hash(cell + float3(1, 1, 1)));
        float4 z = lerp(lower, upper, f.z);
        return lerp(lerp(z.x, z.y, f.x), lerp(z.z, z.w, f.x), f.y);
    }
};

CourtyardCloudNoise noise;
float3 skyPoint = d * float3(4.2, 5.0, 9.5) + float3(19.1, 4.9, 23.8);
float layer = noise.sample(skyPoint) * .63;
layer += noise.sample(skyPoint * 2.18) * .27;
layer += noise.sample(skyPoint * 4.32) * .10;
float density = smoothstep(.21, .74, layer);
float3 clearPatch = float3(1.02, 1.10, 1.20);
float3 rainCloud = float3(.57, .64, .72);
float3 bank = lerp(clearPatch, rainCloud, density) * CourtyardCloudValue;
float upperSkyMix = smoothstep(.086, .257, d.z) * saturate(CourtyardCloudBank);
float3 overcast = lerp(woodlandHorizon, bank, upperSkyMix);
float eastOpening = smoothstep(.24, .51, d.y) * smoothstep(-.035, .085, d.z);
eastOpening *= 1. - smoothstep(.21, .43, d.z);
float3 easternCloud = lerp(float3(1.46, 1.54, 1.63), float3(.88, .94, 1.02), density);
return lerp(overcast, overcast + easternCloud, saturate(CourtyardEastSky * eastOpening));
