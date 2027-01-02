// The watch as a 3D drawing. Reads img/<slug>/model.glb (made by tools/model3d.py) and draws it with flat colours and ink lines,
// without perspective, so that the front lies exactly over front.svg. Loaded only for a watch that has such a file.
const Q = 128, BOX = [200, 248], NORTH = new Float32Array([-0.4, 0.55, 0.75]);
const VS = `#version 300 es
layout(location=0) in vec3 p;layout(location=1) in vec3 n;layout(location=2) in vec2 t;uniform mat3 R;uniform vec2 f,o;uniform float lift;out vec3 N;out vec2 T;
void main(){vec3 q=R*(p/${Q}.);N=R*n;T=t;gl_Position=vec4((q.xy-o)*f,-(q.z+lift)/300.,1.);}`;
// colour goes to the first picture; direction and part number to the second, from which the ink lines are found
const FS = `#version 300 es
precision highp float;in vec3 N;in vec2 T;uniform vec4 c;uniform sampler2D s;uniform int kind;uniform float id;uniform vec3 L;layout(location=0) out vec4 a;layout(location=1) out vec4 b;
void main(){vec3 m=normalize(N+vec3(0,0,1e-6));if(!gl_FrontFacing)m=-m;vec4 k=c;
if(kind==1||kind==2){k=texture(s,T);if(kind==1)k.a=1.;}
if(kind==0){float l=dot(m,normalize(L));k.rgb*=l>.45?1.:l>.1?.9:.79;}
if(kind==4)k.a=c.a+.3*pow(1.-m.z,3.);
if(kind==3&&k.a<.5)discard;
a=vec4(k.rgb*k.a,k.a);b=vec4(m.xy*.5+.5,id/255.,1.);}`;
const FS_ID = `#version 300 es
precision highp float;in vec3 N;in vec2 T;uniform sampler2D s;uniform float id;layout(location=1) out vec4 b;void main(){if(texture(s,T).a<.5)discard;b=vec4(.5,.5,id/255.,1.);}`;
const VQ = `#version 300 es
void main(){vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);gl_Position=vec4(p,0.,1.);}`;
const FQ = `#version 300 es
precision highp float;uniform sampler2D A,B,D;uniform float w;out vec4 o;
vec3 dir(vec4 v){vec2 e=v.xy*2.-1.;return vec3(e,sqrt(max(0.,1.-dot(e,e))));}
void main(){ivec2 u=ivec2(gl_FragCoord.xy),z=textureSize(A,0);vec4 c=texelFetch(A,u,0),m=texelFetch(B,u,0);float d=texelFetch(D,u,0).r*600.,outer=0.,inner=0.;int me=int(m.z*255.+.5);
for(int i=0;i<8;i++){float a=float(i)*.392699;vec2 e=vec2(cos(a),sin(a))*w;ivec2 p=clamp(u+ivec2(round(e)),ivec2(0),z-1),q=clamp(u-ivec2(round(e)),ivec2(0),z-1);
vec4 x=texelFetch(B,p,0),y=texelFetch(B,q,0);if((x.a<.5)!=(m.a<.5)||(y.a<.5)!=(m.a<.5))outer+=1.;
if(m.a>.5){e*=.6;p=clamp(u+ivec2(round(e)),ivec2(0),z-1);q=clamp(u-ivec2(round(e)),ivec2(0),z-1);x=texelFetch(B,p,0);y=texelFetch(B,q,0);int h=int(x.z*255.+.5),j=int(y.z*255.+.5);
if(x.a>.5&&y.a>.5&&me!=255&&h!=255&&j!=255){float g=texelFetch(D,p,0).r*600.+texelFetch(D,q,0).r*600.-2.*d;inner+=(h!=me&&h!=254&&me!=254)||(j!=me&&j!=254&&me!=254)?1.:max((me==254?smoothstep(2.4,4.,abs(g)):smoothstep(1.1,2.,abs(g))),smoothstep(.86,.72,dot(dir(x),dir(y))));}}}
float l=max(smoothstep(0.,3.,outer),smoothstep(0.,3.,inner));o=vec4(mix(c.rgb,vec3(.082,.09,.11)*max(c.a,l),l),max(c.a,l));}`;
const srgb = (v) => (v <= 0.0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - 0.055);

function glb(buf) {
  const d = new DataView(buf);
  if (d.getUint32(0, true) !== 0x46546C67) throw new Error('not a 3D file');
  const n = d.getUint32(12, true), json = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, n)));
  return { json, at: 28 + n };
}
// gives { canvas, draw(yaw, pitch, zoom, x, y), free() }, with x, y = the spot in the middle, in units of the drawing (200 x 248); or fails, and then the page keeps its normal drawing
export async function open3d(file) {
  const canvas = document.createElement('canvas'), gl = canvas.getContext('webgl2', { alpha: true, antialias: false, depth: false });
  if (!gl) throw new Error('no WebGL 2');
  const buf = await file.arrayBuffer(), { json: J, at } = glb(buf), view = (i) => { const v = J.bufferViews[i]; return new Uint8Array(buf, at + (v.byteOffset || 0), v.byteLength); };
  const program = (vs, fs) => {
    const p = gl.createProgram();
    for (const [type, text] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) { const s = gl.createShader(type); gl.shaderSource(s, text); gl.compileShader(s); gl.attachShader(p, s); }
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p) || 'shader');
    return { p, u: new Proxy({}, { get: (o, k) => (o[k] ??= gl.getUniformLocation(p, k)) }) };
  };
  const main = program(VS, FS), ids = program(VS, FS_ID), ink = program(VQ, FQ);
  const pictures = await Promise.all((J.images || []).map((i) => createImageBitmap(new Blob([view(i.bufferView)], { type: i.mimeType }), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' })));
  const aniso = gl.getExtension('EXT_texture_filter_anisotropic');
  const textures = pictures.map((im) => {
    const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im); gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    if (aniso) gl.texParameterf(gl.TEXTURE_2D, aniso.TEXTURE_MAX_ANISOTROPY_EXT, 8);
    im.close(); return t;
  });
  const items = [];
  J.nodes.slice(1).forEach((node, k) => J.meshes[node.mesh].primitives.forEach((p) => {
    const m = J.materials[p.material], tex = m.pbrMetallicRoughness.baseColorTexture, vao = gl.createVertexArray(); gl.bindVertexArray(vao);
    for (const [loc, key, size] of [[0, 'POSITION', 3], [1, 'NORMAL', 3], [2, 'TEXCOORD_0', 2]]) {
      if (p.attributes[key] === undefined) continue;
      const a = J.accessors[p.attributes[key]]; gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, view(a.bufferView), gl.STATIC_DRAW);
      gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, size, a.componentType, !!a.normalized, J.bufferViews[a.bufferView].byteStride, 0);
    }
    const ix = J.accessors[p.indices]; gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, view(ix.bufferView), gl.STATIC_DRAW);
    const see = m.alphaMode === 'BLEND', c = m.pbrMetallicRoughness.baseColorFactor || [1, 1, 1, 1];
    items.push({ vao, n: ix.count, type: ix.componentType, c: [...c.slice(0, 3).map(srgb), c[3]], tex: tex && textures[J.textures[tex.index].extensions.EXT_texture_webp.source], kind: m.name === 'glass' ? 4 : tex ? (see ? 2 : 1) : m.name.startsWith('line') ? 3 : 0, id: m.name === 'back' ? 254 : k % 250 + 1 });
  }));
  const A = gl.createTexture(), B = gl.createTexture(), D = gl.createTexture(), fb = gl.createFramebuffer(), none = gl.createVertexArray(), blank = gl.createTexture();
  gl.bindTexture(gl.TEXTURE_2D, blank); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4));
  let W = 0, H = 0;
  const size = () => {
    const w = Math.round(canvas.clientWidth * 2) || 400, h = Math.round(canvas.clientHeight * 2) || 496;      // always twice as fine, for smooth lines
    if (w === W && h === H) return;
    W = canvas.width = w; H = canvas.height = h; gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
    [[A, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, gl.COLOR_ATTACHMENT0], [B, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, gl.COLOR_ATTACHMENT1], [D, gl.DEPTH_COMPONENT24, gl.DEPTH_COMPONENT, gl.UNSIGNED_INT, gl.DEPTH_ATTACHMENT]].forEach(([t, inner, f, type, to]) => {
      gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, inner, W, H, 0, f, type, null);
      for (const k of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, k, gl.NEAREST);
      gl.framebufferTexture2D(gl.FRAMEBUFFER, to, gl.TEXTURE_2D, t, 0);
    });
    if (gl.checkFramebufferStatus(gl.FRAMEBUFFER) !== gl.FRAMEBUFFER_COMPLETE) throw new Error('no drawing surface');
  };
  let last = [0, 0, 1, 0, 0], lost = false;
  const draw = (...to) => {
    if (to.length) last = to;
    const [yaw, pitch, zoom = 1, x = 0, y = 0] = last;
    if (lost) return;
    size();
    const a = yaw * Math.PI / 180, b = pitch * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a), cb = Math.cos(b), sb = Math.sin(b);
    const R = [ca, sb * sa, cb * sa, 0, cb, -sb, -sa, sb * ca, cb * ca], fit = 1 - 0.05 * Math.abs(Math.sin(2 * b)), unit = H / BOX[1] * zoom, f = [2 * fit * unit / W, 2 * fit * unit / H];      // columns; yaw 90 looks from 3 o'clock, pitch -90 from 12
    const use = (o) => { gl.useProgram(o.p); gl.uniformMatrix3fv(o.u.R, false, R); gl.uniform2fv(o.u.f, f); gl.uniform2f(o.u.o, x / fit, -y / fit); gl.uniform1i(o.u.s, 0); gl.uniform1f(o.u.lift, 0); };
    const put = (o, i) => { gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, i.tex || blank); gl.uniform1f(o.u.id, i.kind === 2 || i.kind === 3 ? 255 : i.id); gl.bindVertexArray(i.vao); gl.drawElements(gl.TRIANGLES, i.n, i.type, 0); };
    gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.viewport(0, 0, W, H); gl.drawBuffers([gl.COLOR_ATTACHMENT0, gl.COLOR_ATTACHMENT1]); gl.depthMask(true); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.disable(gl.BLEND); gl.disable(gl.CULL_FACE); use(main); gl.uniform3fv(main.u.L, NORTH);
    const go = (o, kinds) => items.forEach((i) => { if (!kinds.includes(i.kind)) return; if (o === main) { gl.uniform1i(o.u.kind, i.kind); gl.uniform4fv(o.u.c, i.kind === 4 ? [...i.c.slice(0, 3), 0.6 * (1 - Math.abs(R[8])) ** 3] : i.c); } put(o, i); });
    go(main, [0, 1, 3]);
    // flat artwork: its colours are mixed in, then it takes its place in depth
    gl.enable(gl.CULL_FACE); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    items.forEach((i) => {
      if (i.kind !== 2) return;
      use(main); gl.uniform1i(main.u.kind, 2); gl.drawBuffers([gl.COLOR_ATTACHMENT0, gl.NONE]); gl.depthMask(false); gl.enable(gl.BLEND); put(main, i);
      use(ids); gl.drawBuffers([gl.NONE, gl.COLOR_ATTACHMENT1]); gl.depthMask(true); gl.disable(gl.BLEND); put(ids, i);
    });
    use(main); gl.uniform3fv(main.u.L, NORTH); gl.drawBuffers([gl.COLOR_ATTACHMENT0, gl.NONE]); gl.depthMask(false); gl.enable(gl.BLEND); gl.enable(gl.CULL_FACE); go(main, [4]);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, W, H); gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.disable(gl.CULL_FACE); gl.useProgram(ink.p);
    [[A, 'A'], [B, 'B'], [D, 'D']].forEach(([t, k], i) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, t); gl.uniform1i(ink.u[k], i); });
    gl.uniform1f(ink.u.w, Math.max(1, H / BOX[1] * 0.62 * Math.sqrt(zoom))); gl.bindVertexArray(none); gl.drawArrays(gl.TRIANGLES, 0, 3);
  };
  const see = new ResizeObserver(() => draw()); see.observe(canvas);
  canvas.addEventListener('webglcontextlost', () => { lost = true; canvas.dispatchEvent(new Event('gone')); });
  return { canvas, draw, free() { see.disconnect(); gl.getExtension('WEBGL_lose_context')?.loseContext(); } };
}
