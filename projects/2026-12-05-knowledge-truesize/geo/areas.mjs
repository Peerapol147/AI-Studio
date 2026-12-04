import fs from 'fs'; import * as topo from 'topojson-client'; import {geoArea,geoCentroid,geoContains,geoBounds} from 'd3-geo';
const res=process.argv[2]||'50m';
const w=JSON.parse(fs.readFileSync(`node_modules/world-atlas/countries-${res}.json`));
const fc=topo.feature(w,w.objects.countries); const R=6371.0088;
const names=['Thailand','Japan','United Kingdom','South Korea','France','Greenland','Russia','Spain'];
for(const n of names){const f=fc.features.find(f=>f.properties.name===n); if(!f){console.log('missing',n);continue}
 console.log(n,f.id,Math.round(geoArea(f)*R*R),geoCentroid(f).map(x=>x.toFixed(2)).join(','), f.geometry.type, f.geometry.coordinates.length)}
const ru=fc.features.find(f=>f.properties.name==='Russia'); console.log('Crimea in Russia?',geoContains(ru,[34.1,45.0]));
const ua=fc.features.find(f=>f.properties.name==='Ukraine'); console.log('Crimea in Ukraine?',geoContains(ua,[34.1,45.0]));
const fr=fc.features.find(f=>f.properties.name==='France'); fr.geometry.coordinates.forEach((p,i)=>{const g={type:'Polygon',coordinates:p};console.log(' FR',i,Math.round(geoArea(g)*R*R),geoCentroid(g).map(x=>x.toFixed(1)).join(','))});
console.log(fc.features.map(f=>f.properties.name).filter(n=>/Korea|Kingdom|Somali|Cyprus|Kosovo/.test(n)));
