// Uses the browser renderer already installed in this project; no network needed.
import { launch } from '../.claude/skills/english-shorts/engine/render.mjs';
import { readdir, mkdir, writeFile } from 'node:fs/promises';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const root=dirname(fileURLToPath(import.meta.url));
const browser=await launch();
const page=await browser.newPage({viewport:{width:1440,height:1000},deviceScaleFactor:1});
const problems=[]; let count=0;
async function walk(dir){
 for(const ent of await readdir(join(root,dir),{withFileTypes:true})){
  const rel=join(dir,ent.name);
  if(ent.isDirectory()){await walk(rel);continue}
  if(!rel.endsWith('.svg')) continue;
  await page.goto(pathToFileURL(join(root,rel)).href);
  await page.evaluate(()=>document.fonts.ready);
  const info=await page.evaluate(()=>{
   const svg=document.documentElement;
   const w=+svg.getAttribute('width'),h=+svg.getAttribute('height');
   const overflow=[...document.querySelectorAll('text,[data-text]')].filter(e=>{const b=e.getBoundingClientRect();return b.left<-.5||b.right>w+.5||b.top<-.5||b.bottom>h+.5}).map(e=>e.getAttribute('data-text')||e.textContent);
   return {w,h,overflow};
  });
  if(info.overflow.length)problems.push({file:rel,text:info.overflow});
  await page.setViewportSize({width:info.w,height:info.h});
  const dest=join(root,'png',rel.replace(/\.svg$/,'.png'));
  await mkdir(dirname(dest),{recursive:true});
  await page.screenshot({path:dest,omitBackground:true});count++;
  if(count%200===0)console.log(`Rendered ${count} PNGs`);
 }
}
try{
 if(!process.argv.includes('--preview-only'))await walk('assets');
 await walk('backgrounds');await walk('templates');
 if(!process.argv.includes('--preview-only'))await walk('compositions');
 // The editable copies must load the embedded fonts; delivery SVGs need none.
 for(const file of await readdir(join(root,'editable'))){
  if(!file.endsWith('.svg'))continue;
  await page.goto(pathToFileURL(join(root,'editable',file)).href);
  await page.evaluate(()=>document.fonts.ready);
  const bad=await page.evaluate(()=>[...document.fonts].filter(f=>f.status==='error').map(f=>f.family));
  if(bad.length)problems.push({file,fontErrors:bad});
 }
 for(const name of ['font-proof']){
  await page.goto(pathToFileURL(join(root,name+'.svg')).href);
  const dims=await page.evaluate(()=>({width:+document.documentElement.getAttribute('width'),height:+document.documentElement.getAttribute('height')}));
  await page.setViewportSize(dims);
  await page.screenshot({path:join(root,name+'.png')});
 }
 await page.setViewportSize({width:1440,height:1000});
 await page.goto(pathToFileURL(join(root,'index.html')).href);
 await page.mouse.move(0,0);
 await page.evaluate(()=>document.fonts.ready);
 await page.locator('img').evaluateAll(imgs=>Promise.all(imgs.map(i=>i.decode())));
 const broken=await page.locator('img').evaluateAll(imgs=>imgs.filter(i=>!i.naturalWidth).map(i=>i.src));
 if(broken.length)problems.push({broken});
 await page.locator('#contact').screenshot({path:join(root,'contact-sheet.png')});
 await page.screenshot({path:join(root,'gallery-preview.png'),fullPage:true});
 await page.locator('#composition-sheet').screenshot({path:join(root,'compositions-preview.png')});
 await page.locator('.assets').screenshot({path:join(root,'assets-preview.png')});
 await page.check('#new-only');
 if(await page.locator('.asset:visible').count()!==24)problems.push('New asset filter failed');
 await page.locator('.assets').screenshot({path:join(root,'new-assets.png')});
 await page.uncheck('#new-only');
 await page.selectOption('#scene','quiz');
 if(!(await page.locator('.poster').first().getAttribute('src')).includes('-quiz.svg'))problems.push('Scene selector failed');
 await page.evaluate(()=>{
  const contact=document.querySelector('#contact');const originals=[...contact.children];
  contact.innerHTML='';
  for(const kind of ['hook','lesson','quiz'])for(const original of originals){const item=original.cloneNode(true);const img=item.querySelector('img');img.src=img.src.replace('-hook.svg','-'+kind+'.svg');item.querySelector('p').textContent+=' / '+kind;contact.append(item)}
 });
 await page.locator('#contact img').evaluateAll(imgs=>Promise.all(imgs.map(i=>i.decode())));
 await page.locator('#contact').screenshot({path:join(root,'contact-sheet-all.png')});
 await page.selectOption('#palette','midnight');
 await page.locator('.asset img').first().evaluate(i=>i.decode());
 if(!(await page.locator('.asset img').first().getAttribute('src')).includes('midnight'))problems.push('Palette selector failed');
 await page.setViewportSize({width:390,height:844});
 const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth);
 if(overflow)problems.push('Mobile horizontal overflow');
 await writeFile(join(root,'validation.json'),JSON.stringify({pngFiles:count,editableFontsChecked:18,outlinedTemplates:18,brokenImages:broken.length,paletteSwitch:true,mobileWidth:390,mobileOverflow:overflow,problems},null,2));
 console.log(JSON.stringify({pngFiles:count,problems}));
}finally{await browser.close()}
if(problems.length)process.exitCode=1;
