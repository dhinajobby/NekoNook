import pandas as pd,numpy as np,json
from sklearn.cluster import KMeans
x=pd.read_excel('NekoNook_Gaming_Cafe_Hackathon_Dataset.xlsx',sheet_name=None)
k,b,a,s,inv,ad,ops,fb,r,g=[x[n] for n in ['daily_kpis','bookings','addon_sales','sessions','inventory_daily','addons','operations_daily','feedback','rooms','games']]
k['date']=pd.to_datetime(k.date);n=len(k)
def fit(y,dates,h):
    t=np.arange(len(y));d=dates.dt.dayofweek.values
    X=lambda t,d:np.c_[t,np.eye(7)[d]]
    w=np.linalg.lstsq(X(t,d),y,rcond=None)[0]
    fd=pd.date_range(dates.iloc[-1]+pd.Timedelta(days=1),periods=h)
    return np.maximum(0,X(np.arange(len(y),len(y)+h),fd.dayofweek.values)@w),fd
F={}
for key,col in [('Total revenue (₹)','target_total_revenue_inr'),('Room revenue (₹)','target_room_revenue_inr'),('Booked room-hours','target_booked_room_hours')]:
    y=k[col].values.astype(float);p,fd=fit(y,k.date,30)
    bt,_=fit(y[:-28],k.date[:-28],28);act=y[-28:];naive=np.tile(y[-35:-28],4)
    wape=lambda q:round(float(np.abs(act-q).sum()/act.sum()*100),1)
    F[key]=dict(h=[round(float(v)) for v in y[-60:]],f=[round(float(v)) for v in p],hd=[str(v.date())[5:] for v in k.date[-60:]],fd=[str(v.date())[5:] for v in fd],w=wape(bt),nw=wape(naive),sd=round(float(np.std(act-bt))))
k['m']=k.date.dt.strftime('%b')
M=k.groupby('m',sort=False)[['target_total_revenue_inr','target_contribution_profit_inr']].sum().round()
done=b[b.booking_status=='Completed']
dd=pd.to_datetime(done.booking_date).dt.dayofweek
H=pd.crosstab(dd,done.start_time.astype(str).str[:5]).reindex(range(7),fill_value=0)
days=pd.to_datetime(k.date).dt.dayofweek.value_counts()
heat=dict(slots=list(H.columns),v=[[round(float(v/days[i]),1) for v in H.loc[i]] for i in range(7)])
util=ops.groupby(pd.to_datetime(ops.date).dt.dayofweek).room_utilisation_rate.mean()
I=[]
last=pd.to_datetime(inv.date).max()
for _,it in ad.iterrows():
    q=inv[inv.item_id==it.item_id].sort_values('date')
    I.append(dict(n=it.item_name,stock=int(q.closing_stock_units.iloc[-1]),rate=round(float(q.units_sold.tail(28).mean()),2),rp=int(it.reorder_point_units),price=float(it.selling_price_inr),cost=float(it.unit_cost_inr),sold=int(a[a.item_id==it.item_id].quantity.sum())))
asof=pd.to_datetime(done.booking_date).max()
c=done.groupby('customer_id').agg(v=('booking_id','count'),room=('net_booking_revenue_inr','sum'),last=('booking_date','max'))
c['spend']=c.room+a[a.booking_id.isin(done.booking_id)].groupby('customer_id').sales_amount_inr.sum().reindex(c.index).fillna(0)
c['rec']=(asof-pd.to_datetime(c['last'])).dt.days
Z=c[['v','spend','rec']];Z=(Z-Z.mean())/Z.std()
c['k']=KMeans(4,n_init=20,random_state=1).fit_predict(Z)
S=c.groupby('k')[['v','spend','rec']].mean();S['size']=c.k.value_counts();S=S.sort_values('spend',ascending=False)
C=[dict(size=int(q['size']),v=round(float(q.v),1),spend=round(float(q.spend)),rec=round(float(q.rec))) for _,q in S.iterrows()]
gm=done.merge(g,left_on='primary_game_id',right_on='game_id').game_title.value_counts()
fbm=fb.improvement_topic.value_counts()
rooms=done.merge(r,on='room_id').groupby('room_type').agg(rev=('net_booking_revenue_inr','sum'),hrs=('booked_hours','sum'))
cancel=b.booking_status.value_counts()
D=dict(F=F,asof=str(last.date()),M=dict(l=list(M.index),r=M.iloc[:,0].tolist(),p=M.iloc[:,1].tolist()),heat=heat,util=[round(float(v)*100,1) for v in util],I=I,C=C,
 games=[[i,int(v)] for i,v in gm.head(6).items()],fb=[[i,int(v)] for i,v in fbm.head(6).items()],rooms=[[i,round(float(q.rev)),round(float(q.rev/q.hrs))] for i,q in rooms.iterrows()],
 status={i:int(v) for i,v in cancel.items()},ratings=[round(float(fb[c_].mean()),2) for c_ in ['gaming_experience_rating_1to5','cleanliness_rating_1to5','staff_service_rating_1to5']],
 rev=round(float(k.target_total_revenue_inr.sum())),profit=round(float(k.target_contribution_profit_inr.sum())),bk=len(done),cust=len(c),
 l30=round(float(k.target_total_revenue_inr.tail(30).sum())),p30=round(float(k.target_total_revenue_inr.iloc[-60:-30].sum())))
open('d.json','w').write(json.dumps(D))
open('index.html','w',encoding='utf-8').write(open('template.html',encoding='utf-8').read().replace('__D__',json.dumps(D)))
