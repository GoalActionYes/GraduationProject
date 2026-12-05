struct WeatherNoise {
    float sample(float2 p) {
        float2 cell=floor(p);
        float2 f=frac(p);
        f=f*f*(3.-2.*f);
        float k=dot(cell,float2(127.1,311.7));
        float4 v=frac(sin(k+float4(0.,127.1,311.7,438.8))*43758.5453);
        return lerp(lerp(v.x,v.y,f.x),lerp(v.z,v.w,f.x),f.y);
    }
};
WeatherNoise noise;
float2 c = Position.xz + Position.y*.637;
float3 n = abs(normalize(FaceNormal));
float faceBlend = smoothstep(.36,.85,n.z);
c=lerp(c,Position.xy,faceBlend);
float2 pix=max(abs(ddx(c)),abs(ddy(c)));
float fineFade=1.-smoothstep(.25,1.2,max(pix.x,pix.y));
float pore = 1.-smoothstep(.26,.43,noise.sample(c*1.54));
pore*=fineFade*(.53+.47*noise.sample(c*.20));
float pale = smoothstep(.48,.88,noise.sample(c*.293)*.67+noise.sample(c*.051)*.33);
float vertical = noise.sample(float2(Position.x*.137,Position.z*.022));
float wetFoot=(1.-smoothstep(4.,29.,Position.z))*smoothstep(.26,.73,vertical);
float rainTrails=smoothstep(.49,.79,vertical)*(1.-smoothstep(24.,50.,Position.z))*.50;
float damp = lerp(max(wetFoot,rainTrails),0.,faceBlend);
return float3(pore,pale,damp)*saturate(Amount);
