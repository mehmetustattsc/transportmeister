// node build.mjs → index.html (artifact önizleme) + web/ (GitHub Pages, ana ekrana eklenebilir uygulama)
import {readFileSync,writeFileSync,mkdirSync,cpSync} from 'fs';
const data={map:JSON.parse(readFileSync('data/map_de.json','utf8')),balance:JSON.parse(readFileSync('data/balance.json','utf8'))};
const page=readFileSync('src/index.template.html','utf8').replace('/*DATA*/',JSON.stringify(data));
writeFileSync('index.html',page);
const pwaHead=`<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#1b4f9c"><link rel="apple-touch-icon" href="icons/apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Transportmeister">`;
const pwaBody=`<script>if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>`;
mkdirSync('web',{recursive:true});cpSync('public','web',{recursive:true});
writeFileSync('web/index.html',page.replace('</head>',pwaHead+'</head>').replace('</body>',pwaBody+'</body>'));
const sw=readFileSync('public/sw.js','utf8').replace('__BUILD__',Date.now().toString(36));
writeFileSync('web/sw.js',sw);
console.log('index.html + web/ yazıldı');
