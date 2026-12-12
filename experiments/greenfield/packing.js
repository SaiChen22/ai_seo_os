// Orthogonal rotations only. Compare sorted dimensions, then rank by inner volume.
function selectBoxes(boxes, size, action) {
  if (size.length !== 3 || !size.every(x => Number.isFinite(x) && x > 0)) return null;
  const sorted = a => [...a].sort((x,y) => x-y);
  const item = sorted(size);
  const fits = boxes.filter(([, ...dims]) => sorted(dims).every((v,i) => v >= item[i]));
  const volume = ([,a,b,c]) => a*b*c;
  if (action === 'minimum') fits.sort((a,b) => volume(a)-volume(b));
  return (action === 'minimum' ? fits.slice(0,1) : fits).map(x => x[0]);
}
