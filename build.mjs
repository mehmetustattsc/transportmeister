// Veri dosyalarını sayfaya gömer: node build.mjs  →  index.html
import {readFileSync,writeFileSync} from 'fs';
const data={map:JSON.parse(readFileSync('data/map_de.json','utf8')),balance:JSON.parse(readFileSync('data/balance.json','utf8'))};
const t=readFileSync('src/index.template.html','utf8');
writeFileSync('index.html',t.replace('/*DATA*/',JSON.stringify(data)));
console.log('index.html yazıldı');
