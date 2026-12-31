import {Easing} from 'remotion';
import {defineExample, mix, progress, type Variant} from '../../../tools/motion/pair';

// A real pinhole camera. The dolly is identical in both; only the lens (focal length) differs.
const W = 476, H = 380, CX = W / 2, CY = 108, EYE = -0.8, FAR = 8, NEAR = 2.2, SIZE = 118; // EYE = camera height, level with her face. SIZE = px per meter at the subject
const cam = (v: Variant, t: number) => {
  const d = mix(FAR, NEAR, progress(t, 400, 1900, Easing.bezier(0.45, 0, 0.3, 1)));
  return {d, f: v === 'good' ? SIZE * d : SIZE * FAR};
};
const DEPTH = 22, HW = 1.7, UP = 1.95, DN = 1.45;
export default defineExample({
  bad: 'Plain push-in: she simply gets bigger',
  good: 'Dolly zoom: she stays, the hallway stretches',
  height: H, duration: 2720, fps: 25,
  Scene: ({variant, t}) => {
    const {d, f} = cam(variant, t);
    // z is meters behind the subject; negative is in front of her
    const P = (x: number, y: number, z: number) => { const k = f / Math.max(0.12, d + z); return [CX + x * k, CY + (y - EYE) * k] as const; };
    const poly = (...c: [number, number, number][]) => c.map((q) => P(...q).map((n) => n.toFixed(1)).join(',')).join(' ');
    const near = -d + 0.13, bands = [];
    for (let z = DEPTH - 1; z >= -8; z--) {
      const a = Math.max(z, near), b = z + 1;
      if (b <= near) continue;
      const shade = Math.min(0.62, Math.max(0, (z + 4) / 34)), odd = Math.abs(z) % 2 === 1;
      bands.push(
        <g key={z}>
          <polygon points={poly([-HW, DN, a], [HW, DN, a], [HW, DN, b], [-HW, DN, b])} fill={odd ? '#a8322d' : '#7f2027'} />
          <polygon points={poly([-0.55, DN, a], [0.55, DN, a], [0.55, DN, b], [-0.55, DN, b])} fill={odd ? '#e0a63e' : '#a8322d'} />
          <polygon points={poly([-HW, -UP, a], [HW, -UP, a], [HW, -UP, b], [-HW, -UP, b])} fill={odd ? '#efe3c8' : '#dccdab'} />
          {[-1, 1].map((s) => (
            <g key={s}>
              <polygon points={poly([s * HW, -UP, a], [s * HW, DN, a], [s * HW, DN, b], [s * HW, -UP, b])} fill={s < 0 ? '#2f7a70' : '#286b62'} />
              <polygon points={poly([s * HW, 0.55, a], [s * HW, DN, a], [s * HW, DN, b], [s * HW, 0.55, b])} fill="#17443f" />
              {z % 3 === 0 && z + 0.1 > near ? <polygon points={poly([s * HW, -0.85, z + 0.1], [s * HW, DN, z + 0.1], [s * HW, DN, z + 0.9], [s * HW, -0.85, z + 0.9])} fill="#f1d9a7" stroke="#6b3d22" strokeWidth={Math.min(5, (f / (d + z)) * 0.05)} /> : null}
            </g>
          ))}
          <polygon points={poly([-HW, -UP, a], [HW, -UP, a], [HW, DN, a], [-HW, DN, a])} fill="#0d1c22" opacity={shade * 0.06} />
        </g>
      );
    }
    const k = f / d;
    return (
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{display: 'block', background: '#123'}}>
        <polygon points={poly([-HW, -UP, DEPTH], [HW, -UP, DEPTH], [HW, DN, DEPTH], [-HW, DN, DEPTH])} fill="#1f5a53" />
        <polygon points={poly([-0.8, -0.9, DEPTH], [0.8, -0.9, DEPTH], [0.8, DN, DEPTH], [-0.8, DN, DEPTH])} fill="#fff6d8" />
        {bands}
        {/* subject, drawn in meters around her own origin */}
        <g transform={`translate(${CX} ${CY - EYE * k}) scale(${k})`}>
          <ellipse cx="0" cy="1.45" rx="0.5" ry="0.07" fill="#2b0c10" opacity="0.5" />
          <path d="M-.2 .85h.16v.58h-.2zM.04 .85H.2l.04 .58h-.2z" fill="#1c2238" />
          <path d="M-.3-.36C-.22-.46-.1-.5 0-.5s.22 .04 .3 .14L.46 .95C.2 1.03-.2 1.03-.46 .95z" fill="#f4c531" />
          <path d="M-.3-.36L-.47 .42l.13 .05 .14-.55zM.3-.36L.47 .42l-.13 .05-.14-.55z" fill="#dcae1d" /><path d="M0-.48V1" stroke="#b98c10" strokeWidth=".02" />
          <path d="M-.27-.45c-.08-.62 .1-.85 .27-.85s.35 .23 .27 .85c-.1 .06-.44 .06-.54 0z" fill="#3b1d18" />
          <ellipse cx="0" cy="-.86" rx=".185" ry=".24" fill="#e8b48f" /><path d="M-.2-.88c.02-.2 .12-.27 .2-.27s.18 .07 .2 .27c-.12-.02-.2-.09-.24-.16-.02 .08-.08 .14-.16 .16z" fill="#3b1d18" />
          <circle cx="-.07" cy="-.84" r=".022" fill="#23110d" /><circle cx=".07" cy="-.84" r=".022" fill="#23110d" /><ellipse cx="0" cy="-.725" rx=".035" ry=".028" fill="#8d2f2b" />
        </g>
      </svg>
    );
  },
});
