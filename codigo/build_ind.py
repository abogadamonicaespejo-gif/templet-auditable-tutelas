import json,re,csv,glob,collections,os
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
CODES=["LC","RG1","RG2","RG3","RG4","RG5","RG6","CE1","CE2","CE3","CE4","CE5","CE6","CE7","CE8"]
S=["SU201-21","SU041-22","T-373-21","T-217-23","SU451-24","T-515-24"]
d=json.load(open("/mnt/user-data/uploads/Downloads/corridas_prototipo_v1.json",encoding="utf-8"))
wb=Workbook(); rs=wb.active; rs.title="Resumen"
A=load_workbook("ind_completa.xlsx"); B=load_workbook("ind_sinres.xlsx")
# citas por corrida (pasajes individuales)
def citas(folder,s,n):
    import subprocess
    return None
cit={}
log=open("harness_log.txt").read().strip().splitlines() if os.path.exists("harness_log.txt") else []
# Constancias
cs=wb.create_sheet("Constancias")
cs.append(["Corrida","Entrada","Modelo que respondió","Duración (min)","Fecha","Instrucciones","Sentencia según el prototipo","Palabras leídas","Criterios leídos","Citas halladas / citas","Estado"])
res={}
for k,v in d.items():
    if not k.endswith("_pagina"): continue
    base=k[:-7]; m=re.search(r"Constancia:[^\n]*",v).group(0); st=re.search(r"(\d+) de (\d+)\s*criterios analizados\s*(\d+) de (\d+)\s*citas",v)
    ent="texto pegado, sin parte resolutiva ni síntesis" if "sinresolutiva" in base else "texto pegado, sentencia completa (Relatoría)"
    est="descartada: "+("el prototipo identificó la sentencia con otro número" if base.startswith("T-217") else "recorte defectuoso de la entrada") if "descartada" in base else "válida"
    row=[base,ent,"Claude Sonnet 5.5 (claude-sonnet-5-5)" if "claude-sonnet-5-5" in m else "?",re.search(r"en (\d+:\d+) min",m).group(1),re.search(r"Fecha: ([^.]*)\.",m).group(1),re.search(r"Instrucciones: ([^.]*)\.",m).group(1),re.search(r"Sentencia: (Sentencia [^,]*),",m).group(1),re.search(r"([\d.]+) palabras",m).group(1),f"{st.group(1)} de {st.group(2)}",f"{st.group(3)} de {st.group(4)}",est]
    cs.append(row); res[base]=(int(st.group(3)),int(st.group(4)))
# Resumen
rs.append(["Indicador","Valor","Observación"])
for r in list(A["Resumen"].iter_rows(min_row=2,values_only=True))[:4]: rs.append(list(r))
for n in (1,2,3):
    h=sum(res[f"{s}_c{n}"][0] for s in S); t=sum(res[f"{s}_c{n}"][1] for s in S)
    rs.append([f"Citas localizadas en la sentencia, corrida {n} (CL)",f"{h}/{t} ({100*h/t:.1f} %)","Conteo del prototipo por pasaje citado; todas las localizadas son literales"])
H=sum(res[f"{s}_c{n}"][0] for s in S for n in (1,2,3)); T=sum(res[f"{s}_c{n}"][1] for s in S for n in (1,2,3))
rs.append(["Citas localizadas, tres corridas",f"{H}/{T} ({100*H/T:.1f} %)","Las tres no localizadas corresponden a RG5 de SU041-22, una por corrida"])
ok=sum(1 for r in B["Determinaciones"].iter_rows(min_row=2,values_only=True) if r[4]=="Sí")
rs.append(["Sin parte resolutiva: exactitud en la clasificación",f"{ok}/90 ({100*ok/90:.1f} %)","Una corrida por sentencia. LC de T-217-23 no fue reportado por el modelo y se cuenta como no coincidente"])
h=sum(res[f"{s}_sinresolutiva"][0] for s in S); t=sum(res[f"{s}_sinresolutiva"][1] for s in S)
rs.append(["Sin parte resolutiva: citas localizadas",f"{h}/{t} ({100*h/t:.1f} %)","Conteo del prototipo por pasaje citado"])
for name,src in (("Determinaciones",A),("PorCriterio",A),("SinRes_Determinaciones",B),("SinRes_PorCriterio",B)):
    ws=wb.create_sheet(name); 
    for r in src[name.replace("SinRes_","")].iter_rows(values_only=True): ws.append(list(r))
# Verificación
rows=json.load(open("verif_rows.json"))
flag={1:"Nivel I en relevancia constitucional: confirme si el pasaje basta",3:"La cita no aparece en la sentencia y la referencia codifica «no se analiza»",19:"El pasaje habla de inmediatez y la ficha es de subsidiariedad",32:"El pasaje dice que el defecto sí se examina; revise a qué providencia corresponde la ficha",35:"El pasaje dice que el defecto sí se examina; revise a qué providencia corresponde la ficha",40:"El pasaje dice que el defecto sí se examina; revise a qué providencia corresponde la ficha"}
sug_no={3,32,35,40}
vs=wb.create_sheet("Verificacion")
vs.append(["Sentencia","Código","Determinación del modelo","Nivel del modelo","Pasaje citado","Ubicación","Estado de la cita","¿El pasaje sustenta la determinación? (Sí/No)","Nivel correcto (T/I) (Correcto/Incorrecto)","Origen del dato","Sugerencia: ¿sustenta?","Sugerencia: nivel","¿Requiere su criterio?"])
j=0; yel=PatternFill("solid",fgColor="FFF2CC")
tot=sus=nt=nc=0; ptot=psus=pnt=pnc=0
for x in rows:
    haspas=bool((x["pas"] or "").strip()) and x["cita"]!="sin cita"
    if x["prev"]:
        r=[x["s"],x["c"],x["det"],x["niv"],x["pas"],x["ubi"],x["cita"],x["prev"][0],x["prev"][1],"Verificada el 2 de diciembre de 2026 (ficha idéntica)","","",""]
        if haspas: tot+=1; sus+=x["prev"][0]=="Sí"; nt+=1; nc+=x["prev"][1]=="Correcto"
        if haspas: ptot+=1; psus+=x["prev"][0]=="Sí"; pnt+=1; pnc+=x["prev"][1]=="Correcto"
        vs.append(r)
    else:
        s="No" if j in sug_no else "Sí"
        r=[x["s"],x["c"],x["det"],x["niv"],x["pas"],x["ubi"],x["cita"],"","","Pendiente de la codificadora",s,"Correcto",flag.get(j,"")]
        vs.append(r)
        if j in flag:
            for c in vs[vs.max_row]: c.fill=yel
        if haspas: ptot+=1; psus+=s=="Sí"; pnt+=1; pnc+=1
        j+=1
rs.append(["Afirmaciones respaldadas por el pasaje, corrida 1 (AR): fichas ya verificadas",f"{sus}/{tot}","Solo las fichas idénticas a las verificadas el 2 de diciembre; denominador: fichas con pasaje"])
rs.append(["AR provisional con sugerencias sin confirmar",f"{psus}/{ptot} ({100*psus/ptot:.1f} %)","PROVISIONAL: 59 fichas esperan la decisión de la codificadora en la hoja Verificacion"])
rs.append(["Nivel de inferencia correcto, corrida 1 (NI): fichas ya verificadas",f"{nc}/{nt}","Solo las fichas idénticas a las verificadas el 2 de diciembre"])
rs.append(["NI provisional con sugerencias sin confirmar",f"{pnc}/{pnt} ({100*pnc/pnt:.1f} %)","PROVISIONAL: mismas 59 fichas pendientes"])
for w in wb.worksheets:
    for c in w[1]: c.font=Font(bold=True)
    for col in w.columns: w.column_dimensions[col[0].column_letter].width=30
wb.save("indicadores_iteracion2_prototipo.xlsx")
for r in rs.iter_rows(values_only=True): print(r[0],"|",r[1])
print("pendientes:",j,"con pasaje total:",ptot)
