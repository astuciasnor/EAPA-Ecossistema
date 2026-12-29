from pathlib import Path
import sys, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

sys.stdout.reconfigure(encoding='utf-8')
out=Path(__file__).parent/'pca-truta';out.mkdir(exist_ok=True)
d=pd.read_excel('C:/Users/evaldoms/Downloads/The Full Dataset.xlsx',sheet_name='FAS as percentage')
d.columns=d.columns.str.strip()
d=d[pd.to_numeric(d.Week,errors='coerce')>0].copy()
fa=d.columns[11:38].tolist()
groups=['B','D','S','B:D','B:S','S:D','B:S:D']
colors=dict(zip(groups,['#0F3B5F','#2E7D8F','#E89B3C','#62B6B7','#E76F51','#8665A2','#525A65']))
markers=dict(zip(groups,['o','s','^','D','v','P','X']))
names={'B':'B — quironomídeos','D':'D — dáfnias','S':'S — camarões','B:D':'B:D — mistura 1:1','B:S':'B:S — mistura 1:1','S:D':'S:D — mistura 1:1','B:S:D':'B:S:D — mistura 1:1:1'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'savefig.facecolor':'white'})

def fit(frame):
    a=frame.groupby(['Diet Abbv.','Aquarium'],sort=True)[fa].mean()
    z=(a-a.mean())/a.std(ddof=1)
    u,s,v=np.linalg.svd(z.to_numpy(),full_matrices=False)
    for j in range(len(s)):
        if v[j,np.argmax(abs(v[j]))]<0:u[:,j]*=-1;v[j]*=-1
    eigen=s*s/(len(a)-1)
    scores=u*s
    corr=v.T*np.sqrt(eigen)
    display=u[:,:2]*np.sqrt(len(a)-1)
    return dict(a=a,z=z,scores=scores,display=display,corr=corr,ev=eigen/eigen.sum())

def silhouette(x,labels):
    dist=np.linalg.norm(x[:,None,:]-x[None,:,:],axis=2)
    vals=[]
    for i,g in enumerate(labels):
        same=np.where(labels==g)[0];same=same[same!=i]
        aa=dist[i,same].mean()
        bb=min(dist[i,labels==h].mean() for h in np.unique(labels) if h!=g)
        vals.append((bb-aa)/max(aa,bb))
    return float(np.mean(vals))

def draw(ax,f,week,arrows=False):
    points=f['display'];labels=np.array(f['a'].index.get_level_values(0)); tanks=np.array(f['a'].index.get_level_values(1))
    for g in groups:
        p=points[labels==g]
        ax.scatter(*p.T,color=colors[g],marker=markers[g],s=70,edgecolor='white',linewidth=.7,zorder=3)
        # No ellipses: only three UEs per group.
        if not arrows:
            for xy,t in zip(p,tanks[labels==g]):ax.annotate(str(int(t)),xy,xytext=(4,4),textcoords='offset points',fontsize=8,color=colors[g])
    if arrows:
        q=(f['corr'][:,:2]**2).sum(axis=1)
        selected=np.argsort(q)[-8:]
        for j in selected:
            xy=f['corr'][j,:2]*1.7
            ax.annotate('',xy,(0,0),arrowprops=dict(arrowstyle='->',color='#59636A',lw=1,alpha=.85),zorder=2)
            offset=[8 if xy[0]>=0 else -8,5 if xy[1]>=0 else -5]
            if week==12 and fa[j]=='C20:5n-3':offset=[12,9]
            if week==12 and fa[j]=='C22:5n-3':offset=[12,-12]
            if week==8 and fa[j]=='C20:1':offset=[8,10]
            if week==8 and fa[j]=='C16:1n-7':offset=[8,-6]
            if week==8 and fa[j]=='C18:1n-7':offset=[8,5]
            if week==8 and fa[j]=='C18:1n-9':offset=[8,-10]
            label=fa[j].replace('C','',1)
            if week==12:label={'C20:5n-3':'EPA · 20:5n-3','C22:5n-3':'DPA · 22:5n-3','C22:6n-3':'DHA · 22:6n-3'}.get(fa[j],label)
            ax.annotate(label,xy,xytext=offset,textcoords='offset points',fontsize=9,color='#353D42',ha='left' if xy[0]>=0 else 'right',va='center')
    ax.axhline(0,color='#D9E2E6',lw=.8);ax.axvline(0,color='#D9E2E6',lw=.8)
    ax.set_xlabel(f"PC1 ({100*f['ev'][0]:.1f}%)");ax.set_ylabel(f"PC2 ({100*f['ev'][1]:.1f}%)")
    ax.set_title(f'Semana {week} · PC1 + PC2 = {100*f["ev"][:2].sum():.1f}%',fontweight='bold',color='#0F3B5F')
    ax.set_xlim(-3.2,3.2);ax.set_ylim(-3.2,3.2);ax.set_aspect('equal');ax.grid(alpha=.15)

fits={week:fit(d[d.Week==week]) for week in [4,8,12]}
fig,axs=plt.subplots(1,3,figsize=(16,6))
for ax,(week,f) in zip(axs,fits.items()):draw(ax,f,week)
handles=[Line2D([],[],marker=markers[g],color='none',markerfacecolor=colors[g],markersize=8,label=names[g]) for g in groups]
fig.legend(handles=handles,loc='lower center',ncol=4,frameon=False,bbox_to_anchor=(.5,.015))
fig.suptitle('Truta-do-lago: separação das dietas nas três ocasiões',fontsize=17,color='#0F3B5F',fontweight='bold')
fig.text(.5,.12,'Cada ponto = média de um aquário (UE); números = aquários. PCA separada por semana, com os mesmos 27 ácidos em % e padronização z.',ha='center',fontsize=10)
fig.subplots_adjust(left=.055,right=.98,top=.85,bottom=.23,wspace=.25)
fig.savefig(out/'comparacao_semanas.png',dpi=180);plt.close(fig)
fig,axs=plt.subplots(1,2,figsize=(13,7))
for ax,week in zip(axs,[8,12]):draw(ax,fits[week],week,True)
fig.suptitle('Biplots exploratórios: truta-do-lago',fontsize=17,fontweight='bold',color='#0F3B5F')
fig.legend(handles=handles,loc='lower center',ncol=4,frameon=False,bbox_to_anchor=(.5,.01))
fig.text(.5,.14,'Médias por aquário; 27 ácidos na PCA. Exibidas 8 setas mais bem representadas no plano, apenas para legibilidade.',ha='center',fontsize=10)
fig.text(.5,.11,'Escores divididos pelo desvio-padrão de cada PC; setas = correlações com os PCs × 1,7. Todos os registros foram mantidos.',ha='center',fontsize=9)
fig.subplots_adjust(left=.07,right=.95,top=.86,bottom=.25,wspace=.25)
fig.savefig(out/'biplots_semanas8_12.png',dpi=200);fig.savefig(out/'biplots_semanas8_12.pdf');plt.close(fig)
fig,ax=plt.subplots(figsize=(10,9))
draw(ax,fits[12],12,True)
fig.suptitle('Truta-do-lago: dietas e perfis de ácidos graxos',fontsize=17,fontweight='bold',color='#0F3B5F')
fig.legend(handles=handles,loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,.015))
fig.text(.5,.16,'21 aquários (3 por dieta) · 27 ácidos em porcentagem, padronizados · nenhuma amostra excluída',ha='center',fontsize=10)
fig.text(.5,.135,'8 setas mais bem representadas no plano. Escores em unidades de DP; setas = correlações × 1,7.',ha='center',fontsize=9)
fig.subplots_adjust(left=.1,right=.93,top=.88,bottom=.23)
fig.savefig(out/'biplot_semana12.png',dpi=200);fig.savefig(out/'biplot_semana12.pdf');plt.close(fig)

metrics={}
for week,f in fits.items():
    labels=np.array(f['a'].index.get_level_values(0))
    metrics[str(week)]={'n_ue':len(f['a']),'n_fish':int((d.Week==week).sum()),'pc_pct':(f['ev'][:4]*100).tolist(),'silhouette_pc12':silhouette(f['scores'][:,:2],labels),'silhouette_all':silhouette(f['z'].to_numpy(),labels)}
    a=f['a'].reset_index();a.to_csv(out/f'medias_aquarios_semana{week}.csv',index=False)
    q=pd.DataFrame({'acido':fa,'corr_pc1':f['corr'][:,0],'corr_pc2':f['corr'][:,1],'cos2_plano':(f['corr'][:,:2]**2).sum(axis=1)})
    q.to_csv(out/f'variaveis_semana{week}.csv',index=False)
    c=pd.DataFrame(f['scores'][:,:2],columns=['PC1','PC2']);c['dieta']=labels;c['aquario']=f['a'].index.get_level_values(1);c.to_csv(out/f'escores_semana{week}.csv',index=False)
    # Closest centroids relative to within-group radii, for descriptive review.
    cen={g:f['scores'][labels==g,:2].mean(axis=0) for g in groups}
    radius={g:float(np.linalg.norm(f['scores'][labels==g,:2]-cen[g],axis=1).max()) for g in groups}
    pairs=[]
    for i,g in enumerate(groups):
        for h in groups[i+1:]:
            sep=float(np.linalg.norm(cen[g]-cen[h]));pairs.append((sep/(radius[g]+radius[h]),g,h))
    metrics[str(week)]['pares_proximos_raios']=sorted(pairs)[:5]
    print('WEEK',week,json.dumps(metrics[str(week)],ensure_ascii=False))
    print('TOP ARROWS',q.nlargest(8,'cos2_plano').to_string(index=False))
f=fits[12];g=fit(d[(d.Week==12)&(d['Sample Name']!='TL10884v')])
# Sensitivity only. Orthogonal Procrustes alignment accounts for axis sign/rotation.
x=f['scores'][:,:2];y=g['scores'][:,:2];u,s,v=np.linalg.svd(y.T@x);aligned=y@(u@v)
metrics['sensibilidade_semana12']={'amostra':'TL10884v','pc_pct_sem_amostra':(g['ev'][:2]*100).tolist(),'correlacao_configuracao_alinhada':float(np.corrcoef(x.ravel(),aligned.ravel())[0,1])}
print('SENSITIVITY',metrics['sensibilidade_semana12'])
(out/'metricas.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding='utf-8')
