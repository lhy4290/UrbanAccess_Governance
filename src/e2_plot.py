def plot(d,polys,plans,coords,scores,ties):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import shapely
    from shapely.plotting import plot_polygon
    from matplotlib.ticker import StrMethodFormatter
    fig=plt.figure(figsize=(12,7.4),facecolor='#fafaf7')
    colors=['#ad552c','#2464a3','#007969']
    fig.text(.055,.925,'Three frozen plans, one reference scenario',size=21,weight='bold',color='#132a40')
    fig.text(.055,.875,'Taipei pilot    /    3 new sites    /    15 min walking    /    A2 reference    /    387,629 registered adults',size=11)
    for i,p in enumerate(plans):
        ax=fig.add_axes([.05+i*.312,.48,.29,.31])
        for x in polys:
            plot_polygon(shapely.from_wkt(x['wkt_3826']),ax=ax,add_points=False,facecolor='#dce4e3',edgecolor='white',linewidth=.65)
        ax.scatter(*zip(*(coords[k] for k in p['sites'])),s=90,c=colors[i],edgecolor='white',zorder=3)
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_title(p['model']+'   '+['Straight line','Network','Age-specific speeds'][i],color=colors[i],loc='left',weight='bold')
    fig.text(.055,.422,'Additional adults covered under A2',size=14,weight='bold')
    fig.text(.055,.382,'Line = range across all tied optima of each design model. Dot = frozen first solution.',size=10)
    ax=fig.add_axes([.09,.15,.7,.19],facecolor='none')
    for i,(name,n,lo,hi,shared) in enumerate(ties):
        y=2-i
        ax.plot([lo,hi],[y,y],lw=6,color=colors[i],alpha=.35)
        gain=scores[i+1][4]
        ax.scatter(gain,y,s=75,color=colors[i],zorder=4)
        ax.text(gain,y+.18,f'{gain:,}',ha='center',color=colors[i],weight='bold')
        ax.text(18600,y,f'{n:,} optima',va='center',size=10)
    ax.set(xlim=(-400,18000),ylim=(-.5,2.65),yticks=[0,1,2],yticklabels=['A2','A1','A0'],xticks=[0,4000,8000,12000,16000])
    ax.xaxis.set_major_formatter(StrMethodFormatter('{x:,.0f}'))
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    ax.grid(axis='x',alpha=.2)
    fig.text(.055,.045,'Village proxies · Mixed snapshots · No capacity model · '+d.name+'\nTaipei Civil Affairs & Health, NLSC, NHIA, © OpenStreetMap contributors (ODbL)',size=9,color='#496071')
    fig.savefig(d/'plans.png',dpi=170)
