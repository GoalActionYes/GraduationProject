float2 uv = float2(P.y + .21 * P.x, P.z - .08 * P.x) / 95.;
float3 scan = Texture2DSample(MossScan, MossScanSampler, uv).rgb;
float detail = dot(scan, float3(.23, .67, .10));
float colonies = .50 + .27 * sin(P.y * .057 + 1.3 * sin(P.y * .161))
                      + .18 * cos(P.y * .108 + P.z * .14);
float edge = 13. + 27. * saturate(colonies) + 17. * detail;
float foot = 1. - smoothstep(edge * .32, edge, max(0., P.z));
float growth = foot * smoothstep(.25, .80, colonies * .58 + detail * .83);
float damp = (1. - smoothstep(2., edge + 13., P.z)) * (.46 + .54 * colonies);
float3 moss = lerp(float3(.035, .047, .021), float3(.115, .139, .057), saturate(detail * 1.7));
float3 result = lerp(Base * (1. - .23 * damp), moss, .92 * growth);
return lerp(Base, result, saturate(WallfootMoss));
