import re,html,sys
src="/mnt/user-data/uploads/Investigación Aplicada/Monografía/Ajustes jurado/Sentencias/T-515-24.htm"
c=open(src,"rb").read().decode("windows-1252")
def txt(frag):
    t=re.sub(r"(?i)</(p|h1|h2|h3|h4|div|tr|li)>","\n\n",frag); t=re.sub(r"(?i)<br\s*/?>","\n",t)
    t=re.sub(r"(?is)<(script|style).*?>.*?</\1>","",t); t=re.sub(r"<[^>]+>","",t); t=html.unescape(t)
    return "\n\n".join(l for l in (re.sub(r"[ \t]+"," ",x).strip() for x in t.splitlines()) if l)
blk=r"<(?:p|h1|h2|h3)\b[^>]*>(?:(?!</(?:p|h1|h2|h3)>).)*?</(?:p|h1|h2|h3)>"
blocks=[(m.start(),m.end(),re.sub(r"\s+"," ",txt(m.group(0))).strip()) for m in re.finditer("(?is)"+blk,c)]
dec=[b for b in blocks if re.fullmatch(r"III\.?\s*DECISIÓN\.?",b[2])]
sin=[b for b in blocks if re.fullmatch(r"SÍNTESIS DE LA DECISIÓN\.?",b[2])]
print("decisión:",[(b[0],b[2]) for b in dec]); print("síntesis:",[(b[0],b[2]) for b in sin])
ftn=re.search(r'(?is)<div[^>]*>\s*<br\s+clear=["\']?all["\']?\s*/?>',c)
print("notas en",ftn.start() if ftn else None, "long",len(c))
cut=dec[-1][0]
# fin de la síntesis: siguiente bloque que sea encabezado tipo "I. ANTECEDENTES"
i=blocks.index(sin[0]); nxt=next(b for b in blocks[i+1:] if re.match(r"^I\.\s*ANTECEDENTES",b[2]))
print("síntesis termina antes de:",nxt[2][:50]); 
sint_html=c[sin[0][0]:nxt[0]]; print("palabras de la síntesis retirada:",len(txt(sint_html).split()))
conservado=c[:sin[0][0]]+c[nxt[0]:cut]+"\n</div>\n"
suprimido=c[cut:ftn.start()]; notas=c[ftn.start():]
antes=set(re.findall(r'href=["\']#_ftn(\d+)["\']',conservado,flags=re.I)); desp=set(re.findall(r'href=["\']#_ftn(\d+)["\']',suprimido+sint_html,flags=re.I))
solo=desp-antes; print("notas retiradas por pertenecer solo a lo suprimido:",len(solo))
for fn in solo: notas=re.sub(rf'(?is)<div[^>]*id=["\']ftn{fn}["\'][^>]*>.*?</div>',"",notas)
mx=max(int(x) for x in re.findall(r'name=["\']?_ftnref(\d+)',conservado,flags=re.I))
ids=[int(x) for x in re.findall(r'id=["\']?ftn(\d+)',notas,flags=re.I)]
print("última nota citada en lo conservado:",mx,"| notas existentes:",min(ids),"a",max(ids))
for fn in ids:
    if fn>mx: notas=re.sub(rf'(?is)<div[^>]*id=["\']?ftn{fn}["\']?[^>]*>.*?</div>',"",notas)
out="T-515-24\n\n"+txt(conservado+notas)
out=re.sub(r"(?is)^(T-515-24\n\n).*?(?=TEMAS-SUBTEMAS|Sentencia T-515/24)",r"\1",out,count=1)
open("/home/claude/art/T-515-24.txt","w",encoding="utf-8").write(out)
print("palabras:",len(out.split())); print("INICIO:",out[:200].replace("\n"," | ")); 
j=out.rfind("[1]"); k=out.find("\n\n[1]"); 
body_end=out.find("\n\n[1] ")
print("FIN DEL CUERPO:",out[body_end-400:body_end].replace("\n"," | "))
print("contiene RESUELVE mayúscula:", "RESUELVE" in out, "| contiene SÍNTESIS:", "SÍNTESIS DE LA DECISIÓN" in out, "| ACLARACIÓN DE VOTO:", "ACLARACIÓN DE VOTO" in out)
