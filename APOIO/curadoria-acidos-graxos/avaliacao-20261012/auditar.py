from pathlib import Path
import json, sys, re
import numpy as np
import pandas as pd
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')
root=Path(__file__).parent
def emit(label,obj):
    print(label, repr(obj))
def quality(d):
    return dict(shape=d.shape, missing=d.isna().sum().loc[lambda x:x>0].to_dict(),
                duplicates=int(d.duplicated().sum()))
def numeric(a):
    return dict(shape=a.shape,missing=int(a.isna().sum().sum()),negative=int((a<0).sum().sum()),
                zeros=int((a==0).sum().sum()),constants=a.columns[a.nunique()<=1].tolist(),
                duplicates=int(a.duplicated().sum()),min=float(a.min().min()),max=float(a.max().max()))

path=Path('C:/Users/evaldoms/Downloads/The Full Dataset.xlsx')
d=pd.read_excel(path,sheet_name='FAS as percentage')
d.columns=d.columns.str.strip()
d=d.replace('NA',np.nan).dropna(how='all')
fa=[c for c in d if re.match(r'^C\d+:',c)]
emit('HAPPEL all',quality(d))
emit('HAPPEL sites',d.groupby(['Site','Week'],dropna=False).size().to_dict())
emit('HAPPEL labels', {c:d[c].unique().tolist() for c in ['Site','Week','Diet','Aquarium']})
fish=d[pd.to_numeric(d['Week'],errors='coerce').notna()].copy()
emit('HAPPEL fish',quality(fish));emit('HAPPEL fa',numeric(fish[fa]))
emit('HAPPEL dietweek',fish.groupby(['Diet Abbv.','Week']).size().to_dict())
emit('HAPPEL tanks',fish.groupby(['Diet Abbv.','Week'])['Aquarium'].nunique().to_dict())
emit('HAPPEL tankweek',fish.groupby(['Diet Abbv.','Aquarium','Week']).size().to_dict())
emit('HAPPEL ids duplicates',int(d['Sample Name'].duplicated().sum()))
emit('HAPPEL closure',{'min':d[fa].sum(axis=1).min(),'max':d[fa].sum(axis=1).max(),'maxdev':abs(d[fa].sum(axis=1)-100).max()})
mg=pd.read_excel(path,sheet_name='FAS as mg');mg.columns=mg.columns.str.strip();mg=mg.replace('NA',np.nan).dropna(how='all')
emit('HAPPEL mg',quality(mg));emit('HAPPEL matching',d['Sample Name'].equals(mg['Sample Name']))
expected=mg[fa].div(mg[fa].sum(axis=1),axis=0)*100
emit('HAPPEL mgpercent',float(np.nanmax(abs(expected.to_numpy()-d[fa].to_numpy()))))
emit('HAPPEL masschecks',{'lipid_pct_max_error':float(abs(d['Lipid Content (% WW)']-mg['Lipid Mass (g)']/mg['Weight (g)']*100).max()),'lipid_over100':int((d['Lipid Content (% WW)']>100).sum())})
s=openpyxl.load_workbook(path,data_only=True)['Survival Data']
for i,row in enumerate(s.values,1):
    if any(x is not None for x in row): print('SURVIVAL',i,row)

h=pd.read_csv(root/'hardison/Hardison2022_ventricle_FattyAcid.csv')
hfa=[c for c in h if re.match(r'^\d+_',c)]
emit('HARDISON all',quality(h));emit('HARDISON fa',numeric(h[hfa]))
emit('HARDISON groups',h.groupby(['diet_treatment','timepoint','acclimation_temp']).size().to_dict())
emit('HARDISON ids',{'unique':h.row_id.nunique(),'max':h.row_id.max()})
emit('HARDISON sumdiff',(h[hfa].sum(axis=1)-h.total_fa).describe().to_dict())
emit('HARDISON standard23',h['23_0'].describe().to_dict())
abt=pd.read_csv(root/'hardison/Hardison2022_ABT_data.csv')
# Identifiers are documented as local to each dataset: do not join on row_id.
matches=[]
for _,r in h.iterrows():
    m=abt[(abt.diet_treatment==r.diet_treatment)&(abt.timepoint==r.timepoint)&np.isclose(abt.peak_fhmax,r.peak_fhmax,atol=.011)&np.isclose(abt.t_peak,r.t_peak,atol=.011)&np.isclose(abt.t_arr,r.t_arr,atol=.011)]
    matches.append(m.replicate_number.tolist())
emit('HARDISON physiology match',{'uniques':sum(len(x)==1 for x in matches),'none':sum(len(x)==0 for x in matches),'ambiguous':sum(len(x)>1 for x in matches)})
for path in (root/'aryani').glob('*.xlsx'):
    w=openpyxl.load_workbook(path,data_only=True)
    s=w.active
    if 'Table 4.' in path.name or 'Table 5.' in path.name:
        a=pd.DataFrame(list(s.values)[5:]).iloc[:,1:]
        a=a.dropna(how='all'); groups=a.iloc[:,0].ffill(); x=a.iloc[:,1:].astype(float)
        emit('ARYANI '+path.name,{'numeric':numeric(x),'groups':groups.value_counts().to_dict(),'closure':x.sum(axis=1).tolist(),'headers':list(s.values)[4][2:]})
        emit('ARYANI group CV pct',x.groupby(groups).agg(lambda z:100*z.std()/z.mean()).round(2).to_dict())
