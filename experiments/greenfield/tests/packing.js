// Concatenate after packing.js. Use an independent enumeration of all orientations.
const samples = [['B',5,3,4],['A',2,2,2],['C',2,3,3]];
let checks = 0;
for(let x=1;x<=6;x++) for(let y=1;y<=6;y++) for(let z=1;z<=6;z++) {
  const rotations = [[x,y,z],[x,z,y],[y,x,z],[y,z,x],[z,x,y],[z,y,x]];
  const fits = samples.filter(([,a,b,c]) => rotations.some(([l,w,h]) => l<=a && w<=b && h<=c));
  const expected = fits.map(x=>x[0]);
  const min = ['A','C','B'].filter(k=>expected.includes(k)).slice(0,1);
  for (const [mode,want] of [['fit',expected],['minimum',min]]) {
    const result = selectBoxes(samples,[x,y,z],mode);
    if(JSON.stringify(result)!==JSON.stringify(want)) throw Error('Mismatch '+[x,y,z,mode]);
    checks++;
  }
}
for (const v of [0,-1,NaN,Infinity]) {
  if(selectBoxes(samples,[1,2,v],'fit')!==null) throw Error('Invalid size accepted');
  checks++;
}
console.log(checks+' solver checks passed');
