// สร้าง video/assets/geo.js จาก Natural Earth (world-atlas 4.1.0, public domain)
// ประเทศเทียบ: 10m (รายละเอียด) / ใหญ่: 50m; รัสเซียตัดไครเมียออก (CIA 17,098,242 ไม่รวมไครเมีย); ฝรั่งเศส = เฉพาะเมืองแม่ (ยุโรป+คอร์ซิกา)
import fs from 'fs'; import * as topo from 'topojson-client'; import {geoArea,geoCentroid,geoContains} from 'd3-geo';
const load=r=>{const w=JSON.parse(fs.readFileSync(`node_modules/world-atlas/countries-${r}.json`));return w};
const w10=load('10m'), w50=load('50m');
const fc=w=>topo.feature(w,w.objects.countries).features;
const get=(w,n)=>fc(w).find(f=>f.properties.name===n);
const R=6371.0088, q=x=>Math.round(x*100)/100;
const round=g=>({type:g.type,coordinates:JSON.parse(JSON.stringify(g.coordinates),(k,v)=>typeof v==='number'?q(v):v)});
const polys=(f,keep)=>({type:'MultiPolygon',coordinates:(f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates).filter(p=>keep(p))});
const ctr=p=>geoCentroid({type:'Polygon',coordinates:p});
const out={};
out.TH=round(get(w10,'Thailand').geometry);
out.JP=round(get(w10,'Japan').geometry);
out.UK=round(get(w10,'United Kingdom').geometry);
out.KR=round(get(w10,'South Korea').geometry);
out.FR=round(polys(get(w10,'France'),p=>{const [x,y]=ctr(p);return x>-10&&x<15&&y>40}));
out.GL=round(get(w50,'Greenland').geometry);
out.RU=round(polys(get(w50,'Russia'),p=>!geoContains({type:'Polygon',coordinates:p},[34.1,45.0])));
// แอฟริกาทั้งทวีป = ประเทศที่ศูนย์กลางอยู่ในกรอบแอฟริกา ตัดตะวันออกกลาง/เมดิเตอร์เรเนียนออก แล้ว merge เป็นก้อนเดียว (ไม่มีเส้นพรมแดน)
const notAF=new Set(['Yemen','United Arab Emirates','Syria','Saudi Arabia','Qatar','Oman','Malta','Lebanon','Kuwait','Jordan','Israel','Palestine','Iraq','Iran','N. Cyprus','Cyprus','Bahrain']);
const afGeoms=w50.objects.countries.geometries.filter(g=>{const f=topo.feature(w50,g);const [x,y]=geoCentroid(f);return x>-26&&x<64&&y>-48&&y<38&&!notAF.has(g.properties.name)});
out.AF=round(topo.merge(w50,afGeoms));
const land=topo.feature(w50,w50.objects.land);
const lg=land.type==='FeatureCollection'?land.features[0].geometry:land.geometry;
out.LAND=round({type:'MultiPolygon',coordinates:lg.coordinates.filter(p=>ctr(p)[1]>-60)});
const cia={TH:513120,JP:377915,UK:243610,KR:99720,FR:551500,GL:2166086,RU:17098242,AF:30370000};
const rep={};
for(const k of Object.keys(cia)){const a=geoArea(out[k])*R*R;rep[k]={geom_km2:Math.round(a),cia_km2:cia[k],diff_pct:+((a/cia[k]-1)*100).toFixed(2),centroid:geoCentroid(out[k]).map(q)}}
console.table(rep);
fs.writeFileSync('../video/assets/geo.js','window.GEO='+JSON.stringify(out)+';');
fs.writeFileSync('../geo-check.json',JSON.stringify(rep,null,1));
console.log('bytes',fs.statSync('../video/assets/geo.js').size);
