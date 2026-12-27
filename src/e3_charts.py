import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import shapely
from shapely.plotting import plot_polygon
from travel import read

def plot(d,scores,cfg,pop,candidates,reference,ties,matrix):
    assert scores==read(matrix)
    sites={x['id']:(float(x['x']),float(x['y'])) for x in read(candidates)}
    shapes=[shapely.from_wkt(x['wkt_3826']) for x in read(pop)]
    names=['Older speed 2.4 km/h','Older speed 3.6 km/h','10-minute limit','20-minute limit','Residential footprints','Pilot clinics only']
    colors=['#aa4c27','#276797','#087368']
    navy='#192f45'
    fig=plt.figure(figsize=(12,9.2),facecolor='#fafaf7')
    fig.text(.05,.94,'How much coverage is lost when assumptions change?',size=19,color=navy,weight='bold')
    fig.text(.05,.90,'Taipei pilot    /    387,629 registered adults    /    Three new sites per plan    /    Fixed E2 selections',size=11)
    for i,p in enumerate(cfg['fixed']):
        ax=fig.add_axes([.055+i*.314,.62,.27,.22])
        for poly in shapes:plot_polygon(poly,ax=ax,facecolor='#d5e0e2',edgecolor='white',linewidth=.6,add_points=False)
        ax.scatter(*zip(*(sites[s] for s in p['sites'])),s=66,c=colors[i],edgecolors='white',zorder=3)
        ax.set_title(p['model']+'    '+['Straight line','Network','Age-specific speeds'][i],color=colors[i],loc='left',size=12,weight='bold')
        ax.set_aspect('equal')
        ax.axis('off')
    lookup={(x['scenario'],x['plan']):x for x in scores}
    for j,(metric,title) in enumerate([('regret_pp','Coverage regret  /  pp'),('older','Adults aged 65+ covered  /  %')]):
        ax=fig.add_axes([.216+.39*j,.203,.35,.323])
        mat=np.array([[float(lookup[s,m][metric]) for m in ['A0','A1','A2']] for s in cfg['heldout']])
        if j:mat*=100
        ax.imshow(mat,cmap=['Oranges','GnBu'][j],aspect='auto',vmin=[0,70][j],vmax=[6,100][j])
        ax.set_title(title,loc='left',fontsize=12,color=navy,pad=13,weight='bold')
        ax.set_xticks(range(3),['A0','A1','A2'])
        ax.xaxis.tick_top()
        ax.set_yticks(range(6),names if j==0 else ['']*6)
        ax.tick_params(length=0,pad=7,labelsize=10)
        ax.spines[:].set_visible(False)
        for (r,c),x in np.ndenumerate(mat):
            ax.text(c,r,f'{x:.2f}',ha='center',va='center',color='white' if x>[3.5,89][j] else navy,weight='bold')
        for y in range(1,6):ax.axhline(y-.5,color='white',lw=2)
        for x in range(1,3):ax.axvline(x-.5,color='white',lw=2)
        for c,x in enumerate(mat.mean(axis=0)):ax.text(c,6.12,f'{x:.2f}',ha='center',color=navy,weight='bold')
        if j==0:ax.text(-.58,6.12,'Unweighted mean',ha='right',color=navy,weight='bold')
    fig.text(.05,.103,'Regret = best achievable coverage in that scenario minus fixed-plan coverage, in percentage points.',color=navy,fontsize=10)
    fig.text(.05,.073,'One optimum per model is shown. Other tied optima may perform differently. Scenarios are not forecasts.',color=navy,fontsize=10)
    fig.text(.05,.032,'E2 / E3   ·   '+d.name+'   ·   Taipei Civil Affairs & Health, NLSC, NHIA, © OpenStreetMap contributors (ODbL)',size=9,color='#47617b')
    fig.savefig(d/'stress.png',dpi=175)
    fig.savefig(d/'stress.svg',metadata={'Date':None})
