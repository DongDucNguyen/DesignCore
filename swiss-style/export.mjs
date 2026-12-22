import {launch} from '../.claude/skills/english-shorts/engine/render.mjs';
import {readdir,mkdir,writeFile} from 'node:fs/promises';
import {dirname,join} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
const root=dirname(fileURLToPath(import.meta.url)),browser=await launch();
const page=await browser.newPage({viewport:{width:1440,height:1000},deviceScaleFactor:1});
const problems=[];let count=0;
async function open(rel){await page.goto(pathToFileURL(join(root,rel)).href);await page.evaluate(()=>document.fonts.ready)}
async function walk(dir){for(const ent of await readdir(join(root,dir),{withFileTypes:true})){
 const rel=join(dir,ent.name);if(ent.isDirectory()){await walk(rel);continue}if(!rel.endsWith('.svg'))continue;
 await open(rel);const d=await page.evaluate(()=>{const s=document.documentElement,w=+s.getAttribute('width'),h=+s.getAttribute('height');return {w,h,overflow:[...document.querySelectorAll('[data-text]')].filter(e=>{const b=e.getBoundingClientRect();return b.left<-.5||b.top<-.5||b.right>w+.5||b.bottom>h+.5}).map(e=>e.dataset.text)}});
 if(d.overflow.length)problems.push({file:rel,overflow:d.overflow});await page.setViewportSize({width:d.w,height:d.h});const dest=join(root,'png',rel.replace(/\.svg$/,'.png'));await mkdir(dirname(dest),{recursive:true});await page.screenshot({path:dest,omitBackground:true});if(++count%100===0)console.log(`Rendered ${count} PNGs`);
}}
try{
 if(!process.argv.includes('--preview-only')){await walk('assets');await walk('compositions')}
 await walk('templates');await walk('backgrounds');
 for(const f of await readdir(join(root,'editable'))){await open('editable/'+f);if(await page.evaluate(()=>[...document.fonts].some(f=>f.status==='error')))problems.push({fontError:f})}
 await open('font-proof.svg');await page.setViewportSize({width:1400,height:500});await page.screenshot({path:join(root,'font-proof.png')});
 await open('index.html');await page.setViewportSize({width:1440,height:1000});await page.locator('img').evaluateAll(xs=>Promise.all(xs.map(x=>x.decode())));
 await page.locator('#contact').screenshot({path:join(root,'contact-sheet.png')});await page.locator('.assets').screenshot({path:join(root,'assets-preview.png')});await page.locator('#composition-sheet').screenshot({path:join(root,'compositions-preview.png')});await page.screenshot({path:join(root,'gallery-preview.png'),fullPage:true});
 await page.selectOption('#scene','quiz');await page.locator('.poster').evaluateAll(xs=>Promise.all(xs.map(x=>x.decode())));if(!(await page.locator('.poster').first().getAttribute('src')).endsWith('-quiz.svg'))problems.push('Scene switch failed');
 await page.selectOption('#palette','ocean');await page.locator('.asset img,.cluster img').evaluateAll(xs=>Promise.all(xs.map(x=>x.decode())));if(!(await page.locator('.asset img').first().getAttribute('src')).includes('/ocean/'))problems.push('Palette switch failed');
 const broken=await page.locator('img').evaluateAll(xs=>xs.filter(x=>!x.naturalWidth).length);if(broken)problems.push({broken});
 await page.setViewportSize({width:390,height:844});const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth);if(overflow)problems.push('Mobile overflow');
 await page.screenshot({path:join(root,'mobile-preview.png'),fullPage:true});
 await page.setViewportSize({width:1500,height:1320});await page.setContent('<style>body{margin:0;padding:20px;background:#ded2bc;display:grid;grid-template-columns:repeat(6,1fr);gap:12px;align-content:start}img{width:100%}</style>'+ (await readdir(join(root,'templates'))).filter(x=>x.endsWith('.svg')).map(x=>`<img src="${pathToFileURL(join(root,'templates',x)).href}">`).join(''));
 await page.locator('img').evaluateAll(xs=>Promise.all(xs.map(x=>x.decode())));await page.screenshot({path:join(root,'contact-sheet-all.png'),fullPage:true});
 await writeFile(join(root,'validation.json'),JSON.stringify({pngFiles:count,editableFontsChecked:(await readdir(join(root,'editable'))).filter(f=>f.endsWith('.svg')).length,mobileWidth:390,mobileOverflow:overflow,brokenImages:broken,problems},null,2));console.log(JSON.stringify({pngFiles:count,problems}));if(problems.length)process.exitCode=1;
}finally{await browser.close()}
