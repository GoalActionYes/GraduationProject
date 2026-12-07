// A break in the low overcast, picked up between the silhouettes of the far trees.
float2 breakAxis = float2(d.y + .012 + .012 * sin(33. * d.z), d.z - .067);
float breakShape = exp(-dot(breakAxis / float2(.047, .055), breakAxis / float2(.047, .055)));
breakShape *= smoothstep(.971, .994, d.x) * smoothstep(.008, .034, d.z);
float breakCloud = lerp(.56, 1., smoothstep(.24, .70, layer));
return courtyardSky + float3(.94, 1., 1.02) * (WoodlandSkyBreak * breakShape * breakCloud);
