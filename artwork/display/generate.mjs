// Generate the GitHub README-only animated edition from the pinned proof 11.
import {readFileSync,writeFileSync,mkdirSync} from "node:fs";
import {createHash} from "node:crypto";
const source=readFileSync(new URL("../production/cover-proof11.svg",import.meta.url),"utf8");
const blob=createHash("sha1").update("blob "+Buffer.byteLength(source)+"\0").update(source).digest("hex");
if(blob!=="872e579ea224ffc4ff9535c506e5676327e24959")throw Error("Proof 11 Git blob mismatch");
function build(source) {
  // Derive all tracks from the selected master, never the rejected loose layers.
  const start=(id)=>{const needle='<g id="'+id+'"';const i=source.indexOf(needle);if(i<0||source.indexOf(needle,i+1)>=0)throw Error("Missing or duplicate layer "+id);return i;};
  const section=(a,b)=>source.slice(start(a),start(b));
  const graph=section("06_network","06b_illustrative_valley_links");
  const valley=section("06b_illustrative_valley_links","09_valley_lighting");
  const trace=section("11_analytical_inset","06_network");
  const mesh=section("11_foreground_mesh","08_typography");
  const attr=(tag,name)=>{const m=tag.match(new RegExp('\\b'+name+'="([^"]+)"'));if(!m)throw Error("Missing "+name);return m[1];};
  const lineSet=s=>[...s.matchAll(/<line\b[^>]*\/>/g)].map(m=>[["x1","y1"].map(k=>attr(m[0],k)).join(" "),["x2","y2"].map(k=>attr(m[0],k)).join(" ")]);
  const route=(s,pts)=>{const edges=lineSet(s);for(let i=1;i<pts.length;i++){const a=pts[i-1],b=pts[i];if(!edges.some(e=>(e[0]===a&&e[1]===b)||(e[1]===a&&e[0]===b)))throw Error("Route not on selected master");}return "M"+pts.join(" L");};
  const graphPath=route(graph,["1230 350","1320 310","1400 395","1490 365","1580 315","1650 420","1550 485"]);
  if(!graph.includes('transform="translate(719 -361) scale(.61)"')||!graph.includes('transform="translate(0 650)"'))throw Error("Graph transform changed");
  const meshPath=route(mesh,["78 2245","176 2222","284 2300","350 2412"]);
  const poly=trace.match(/<polyline\b[^>]*\/>/);if(!poly)throw Error("Missing trace");
  const signalPath="M"+attr(poly[0],"points").split(" ").join(" L");
  const valleyPaths=[...valley.matchAll(/<path\b[^>]*stroke="#9adbf1"[^>]*\/>/g)].map(m=>attr(m[0],"d"));if(valleyPaths.length<9)throw Error("Missing valley tracks");
  const pulse=(id,path,r,color,dur,offset)=>`<g id="readme-motion-${id}" opacity="0"><animate attributeName="opacity" values="0;.85;.85;0" keyTimes="0;.12;.78;1" dur="${dur}s" begin="${offset}s" repeatCount="indefinite"/><animateMotion path="${path}" dur="${dur}s" begin="${offset}s" repeatCount="indefinite" calcMode="paced"/><circle r="${r*2}" fill="${color}" opacity=".14"/><circle r="${r}" fill="${color}"/><circle r="${r*.47}" fill="#f2efe8"/></g>`;
  const wrap=(id,body,transform="")=>`<g id="readme-motion-layer-${id}" class="readme-motion" ${transform?'transform="'+transform+'" ':""}inkscape:groupmode="layer" inkscape:label="README motion: ${id}"><desc>Illustrative display motion only; no measured or operational signal.</desc>${body}</g>`;
  const additions=[
    ["06_network",wrap("signal",pulse("signal",signalPath,7,"#a5e3ff",8,0))],
    ["06b_illustrative_valley_links",wrap("weighted-network",pulse("graph",graphPath,10,"#a5e3ff",12,-2),"translate(719 -361) scale(.61) translate(0 650)")],
    ["09_valley_lighting",wrap("valley",[pulse("valley-a",valleyPaths[0],9,"#a5e3ff",8,-1),pulse("valley-b",valleyPaths[3],9,"#cba36b",12,-4),pulse("valley-c",valleyPaths[8],9,"#a5e3ff",8,-5)].join(""))],
    ["08_typography",wrap("foreground",pulse("mesh",meshPath,7,"#a5e3ff",12,-3))]
  ];
  const style='<style id="readme-motion-accessibility">@media (prefers-reduced-motion: reduce){.readme-motion{display:none}}</style>';
  let result=source.replace("</defs>","</defs>"+style);
  if(result===source)throw Error("Missing defs boundary");
  for(const [id,layer] of additions){const needle='<g id="'+id+'"';result=result.replace(needle,layer+needle);}
  let stripped=result.replace(style,"");for(const [,layer] of additions)stripped=stripped.replace(layer,"");
  if(stripped!==source)throw Error("Original proof changed");
  const ids=[...result.matchAll(/\bid="([^"]+)"/g)].map(x=>x[1]);if(new Set(ids).size!==ids.length)throw Error("Duplicate IDs");
  return result;
}
function displayLabel(svg) {
  const replacements=[["Beale annotation accent","Golden Coast Flights annotation accent"],["California + Beale (locked geographic pair)","California + Golden Coast Flights (locked geographic pair)"],[">BEALE AFB</text>",">GOLDEN COAST FLIGHTS</text>"]];
  for(const [before,after] of replacements){
    if(svg.split(before).length!==2)throw Error("Unexpected label occurrence: "+before);
    svg=svg.replace(before,after);
  }
  return svg;
}
const outputs = [
  ["cover-proof11-motion.svg",displayLabel(build(source))],
  ["cover-proof11-static.svg",displayLabel(source)]
];
for(const [name,output] of outputs){
  const dest=new URL(name,import.meta.url);
  if(process.argv.includes("--check")){
    if(readFileSync(dest,"utf8")!==output)throw Error("Generated SVG drift: "+name);
  }else{writeFileSync(dest,output);}
}
console.log("PASS: pinned master preserved, Golden Coast Flights label in both derivatives, six existing packet tracks");
