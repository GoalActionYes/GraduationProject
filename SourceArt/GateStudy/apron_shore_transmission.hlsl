float depth = saturate(Depth);
float pore = Scan.b - 128. / 255.;
float skin = 1. - smoothstep(.14, .66, depth);
float foothold = smoothstep(.03, .60, saturate(depth + .24 * pore * skin));
float distanceFade = smoothstep(.015, .53, saturate(BankDistance + .17 * pore));
float feather = min(lerp(.27, 1., foothold), distanceFade);
return lerp(Base, Base * feather, saturate(ApronShoreTransmission));
