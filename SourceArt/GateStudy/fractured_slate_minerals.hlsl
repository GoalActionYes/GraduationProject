float3 mineralPoint = RockPosition;
float mottled = .5 + .22 * sin(dot(mineralPoint, float3(.47, .34, .71)))
                   + .16 * sin(dot(mineralPoint, float3(-.91, .72, .37)) + .8)
                   + .12 * cos(dot(mineralPoint, float3(1.64, .93, -.82)));
float scanLuma = dot(Base, float3(.2126, .7152, .0722));
float scanVariation = smoothstep(.10, .24, scanLuma);
float island = smoothstep(.44, .78, mottled);
float fine = .5 + .5 * sin(dot(mineralPoint, float3(2.27, -2.01, 2.59)))
                    * cos(dot(mineralPoint, float3(-1.99, 1.72, 3.06)));
float fineWeight = 1. - smoothstep(.22, .95, length(fwidth(mineralPoint)));
float flecks = lerp(.12, smoothstep(.65, .90, fine), fineWeight);
float faceWeight = lerp(1., .57, fractured);
mineral *= 1. + WestSlateMineralDetail * faceWeight * (-.18 + .55 * island * scanVariation);
mineral += WestSlateMineralDetail * faceWeight * island * scanVariation
           * (.034 + .11 * flecks) * float3(1., .975, .925);
