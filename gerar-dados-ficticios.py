import json,random,datetime,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
random.seed(2026)
models={'LC20':(138,152),'LC25':(210,240),'BRT15':(130,145),'BRT20':(150,170),'BRT20 PREMIUM':(170,190),'BRT20 SLIM':(145,160),'BRT23':(185,200),'BRT25':(235,270),'BRT25 PREMIUM':(250,280),'BRT30':(300,340),'BRT30 SLIM':(290,320),'BRT35':(330,360),'BRT35 SLIM':(320,350)}
mw={'LC20':18,'LC25':8,'BRT15':2,'BRT20':10,'BRT20 PREMIUM':7,'BRT20 SLIM':4,'BRT23':5,'BRT25':9,'BRT25 PREMIUM':5,'BRT30':6,'BRT30 SLIM':4,'BRT35':5,'BRT35 SLIM':3}
reps={'Representante A':30,'Representante B':22,'Representante C':12,'Representante D':6,'Representante E':4,'Representante F':3}
ufs={'MG':14,'PR':12,'SP':12,'SC':9,'RS':8,'MT':8,'GO':6,'BA':6,'MS':5,'ES':4,'RJ':4,'PE':2,'CE':2,'PA':2,'TO':2,'RO':2,'DF':2}
mw_month=[6,8,11,12,10,14,9,11,10,12,7]
def pick(d):return random.choices(list(d),weights=list(d.values()))[0]
rows=[];n=0
for m,c in enumerate(mw_month,1):
 for _ in range(c):
  n+=1;mod=pick(mw);lo,hi=models[mod];day=random.randint(1,28 if m!=11 else 20)
  rows.append({'arquivo':f'contrato-demo-{n:03d}.pdf','comprador':f'CLIENTE EXEMPLO {n:03d}','vendedor':pick(reps),'maquina':mod,'valor':float(random.randint(lo,hi)*1000),'quantidade':1,'incluir':True,'duplicado':'','frete':random.choice(['Comprador','Comprador','Vendedor']),'paginaFrete':3,'uf':pick(ufs),'data':f'2026-{m:02d}-{day:02d}','paginaData':4})
open('data.js','w',encoding='utf-8').write('/* Dados fictícios gerados apenas para demonstração. */\nconst DATA = '+json.dumps(rows,ensure_ascii=False)+';')
months=['Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho','Agosto','Setembro','Outubro','Novembro']
canc=[]
for i in range(1,11):
 m=random.randint(2,11);canc.append({'franquia':random.choice(['FRANQUIA 1','FRANQUIA 2','FRANQUIA 3']),'canal':'INDIRETO','data':f'2026-{random.randint(1,m):02d}-{random.randint(1,28):02d}','comprador':f'CLIENTE CANCELADO {i:02d}','vendedor':pick(reps),'maquina':pick(mw),'mes':months[m-1],'mesOrdem':m,'quantidade':1,'linha':i+1})
open('cancellations-data.js','w',encoding='utf-8').write('/* Dados fictícios gerados apenas para demonstração. */\nconst CANCELLATIONS = '+json.dumps(canc,ensure_ascii=False)+';')
print(len(rows),sum(r['valor'] for r in rows),len(canc))
