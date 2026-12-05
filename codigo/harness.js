// Reutiliza el código del prototipo (templet_auditable_clientes_v1.html) para preparar textos,
// leer las fichas del modelo y comprobar las citas. No modifica el prototipo.
const fs=require('fs'),vm=require('vm'),path=require('path');
const {JSDOM}=require('jsdom');
const HTML=process.env.PROTO;
const src=fs.readFileSync(HTML,'utf8');
function grabFn(name){
  const re=new RegExp('(?:async\\s+)?function\\s+'+name+'\\s*\\(');const m=re.exec(src);if(!m)throw new Error('no fn '+name);
  let k=src.indexOf('{',m.index),d=0,j=k;for(;j<src.length;j++){if(src[j]==='{')d++;else if(src[j]==='}'){d--;if(!d)break}}
  return src.slice(m.index,j+1);
}
function grabLine(startsWith){const i=src.indexOf(startsWith);if(i<0)throw new Error('no line '+startsWith);const j=src.indexOf('\n',i);return src.slice(i,j)}
const code=[
  grabLine('const ABSENT='),
  grabFn('tidy'),grabFn('htmlText'),grabFn('lastMatch'),
  'const WORDS=s=>s.split(/\\s+/).filter(Boolean).length;',
  grabFn('sinVotos'),grabFn('norm'),
  grabLine('const loose='),grabLine('const makeDoc='),grabLine('const pieces='),
  grabFn('inDoc'),grabFn('unquote'),grabFn('keyOf'),grabFn('normDet'),grabFn('parse'),
].join('\n');
const dom=new JSDOM('');
const ctx={DOMParser:dom.window.DOMParser,console};vm.createContext(ctx);vm.runInContext(code+'\nthis.API={htmlText,sinVotos,makeDoc,inDoc,parse,normDet,WORDS,norm};',ctx);
const A=ctx.API;
const CODES=['LC','RG1','RG2','RG3','RG4','RG5','RG6','CE1','CE2','CE3','CE4','CE5','CE6','CE7','CE8'];
const NAMES={LC:'Legitimación en la causa',RG1:'Relevancia constitucional',RG2:'Subsidiariedad',RG3:'Inmediatez',RG4:'Efecto decisivo de la irregularidad procesal',RG5:'Identificación de hechos y derechos',RG6:'No es una sentencia de tutela',CE1:'Defecto orgánico',CE2:'Defecto procedimental',CE3:'Defecto fáctico',CE4:'Defecto material o sustantivo',CE5:'Error inducido',CE6:'Decisión sin motivación',CE7:'Desconocimiento del precedente',CE8:'Violación directa de la Constitución'};
const cmd=process.argv[2];
if(cmd==='prep'){
  const dirIn=process.argv[3], dirOut=process.argv[4];fs.mkdirSync(dirOut,{recursive:true});const meta={};
  for(const f of fs.readdirSync(dirIn).filter(x=>x.endsWith('.htm'))){
    const raw=fs.readFileSync(path.join(dirIn,f));const html=new TextDecoder('windows-1252').decode(raw);
    const t0=A.htmlText(html);const sv=A.sinVotos(t0);
    const n=f.replace('.htm','');fs.writeFileSync(path.join(dirOut,n+'.txt'),sv.text);
    meta[n]={palabras_texto_completo:A.WORDS(t0),palabras_analizadas:A.WORDS(sv.text),palabras_omitidas_votos:sv.omit,votos:sv.n,bytes:Buffer.byteLength(sv.text)};
  }
  fs.writeFileSync(path.join(dirOut,'meta.json'),JSON.stringify(meta,null,1));console.log(JSON.stringify(meta,null,1));
}else if(cmd==='check'){
  const sentName=process.argv[3], txtPath=process.argv[4], respPath=process.argv[5], outTsv=process.argv[6];
  const text=fs.readFileSync(txtPath,'utf8'),resp=fs.readFileSync(respPath,'utf8');
  const doc=A.makeDoc(text);const P=A.parse(resp);const rows=[['Sentencia','Código','Criterio','Providencia atacada','Determinación','Nivel','Pasaje','Ubicación','Cita en la sentencia','Alertas']];
  const st={criterios:0,pasajes:0,literal:0,forma:0,no:0,faltan:[]};
  const order=CODES.concat(['DEC']);
  for(const c of order){
    const L=P.recs[c];
    if(!L||!L.length){if(c!=='DEC')st.faltan.push(c);continue}
    if(c!=='DEC')st.criterios++;
    for(const f of L){
      f.pasajes.forEach(p=>{p.ok=A.inDoc(doc,p.t);st.pasajes++;if(p.ok===2)st.literal++;else if(p.ok===1)st.forma++;else st.no++});
      const v=!f.pasajes.length?'sin cita':f.pasajes.some(p=>!p.ok)?'no aparece':f.pasajes.every(p=>p.ok===2)?'literal':'con diferencias de forma';
      rows.push([sentName,c,c==='DEC'?'Decisión':NAMES[c],f.prov||'',A.normDet(f.det),f.nivel||'',f.pasajes.map(p=>p.t).join(' | '),f.pasajes.map(p=>p.num).filter(Boolean).join(' | '),v,f.alertas.join(' | ')]);
    }
  }
  const clean=s=>String(s).replace(/[\t\r\n]+/g,' ');
  fs.writeFileSync(outTsv,rows.map(r=>r.map(clean).join('\t')).join('\n')+'\n');
  console.log(JSON.stringify({sentencia:sentName,...st}));
}
