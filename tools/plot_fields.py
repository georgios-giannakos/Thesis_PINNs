"""Rebuild field panels from the original archive. Requires NumPy, Matplotlib and Pillow."""
from pathlib import Path
import argparse
import json
import numpy as np
from verify import ROOT, rows, check_file
from vtp_io import read_vtp

def load_fields(folder, archive):
    evidence = rows(folder / "evidence.csv")
    data = {}
    for zone in ("near", "far"):
        parts = []
        for record in evidence:
            if record["role"] != zone:
                continue
            path = archive / record["file"]
            check_file(path, record["sha256"], archive)
            parts.append(read_vtp(path))
        for name in ("x", "y", "u", "v", "p", "k", "ep"):
            if name in parts[0]:
                data[zone + "_" + name] = np.concatenate([part[name] for part in parts])
    for row in rows(folder / "field_statistics.csv"):
        key = row["zone"] + "_" + row["quantity"]
        values = data[key].astype(float)
        finite = values[np.isfinite(values)]
        if len(values) != int(row["n"]) or len(values) - len(finite) != int(row["invalid"]):
            raise ValueError((folder, key, "sample count"))
        if finite.size:
            actual = [finite.min(), finite.mean(), finite.max(), np.sqrt(np.mean(finite**2))]
            recorded = [float(row[t]) for t in ("minimum", "mean", "maximum", "rms")]
            if not np.allclose(actual, recorded, rtol=1e-10, atol=1e-15):
                raise ValueError((folder, key, actual, recorded))
    return data

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator,FormatStrFormatter
from PIL import Image
from io import BytesIO

plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#8192a3','axes.labelcolor':'#234358','text.color':'#122e45','xtick.color':'#41556a','ytick.color':'#41556a','axes.titleweight':'bold','axes.titlelocation':'left','axes.grid':False,'axes.unicode_minus':False})
colors=['#007585','#b94422','#5047a8','#a77b0a','#356ca5','#ac3c77']
def save(fig,path):
    b=BytesIO()
    fig.savefig(b,dpi=118,bbox_inches='tight',pad_inches=.13)
    plt.close(fig)
    b.seek(0)
    with Image.open(b) as im:im.convert('RGB').quantize(colors=224,dither=Image.Dither.NONE).save(path,optimize=True)
def gallery(r, a, output):
    key=r['key'];f=output/(key+'.png')
    cols=[x for x in ('u','v','p','k','ep') if 'near_'+x in a]
    names={'u':'u / U∞','v':'v / U∞','p':'p*','k':'k / U∞²','ep':'ε c / U∞³'}
    fig,ax=plt.subplots(2,len(cols),figsize=(3.05*len(cols),5.95),layout='constrained')
    name='constraint points' if key in ['M09u','M10','M11','M13'] else 'near inference and far constraints' if key=='M08a' else 'inference points'
    label = 'archived sample'
    if 'reported_step' in r:
        label = f"reported step {r['reported_step']:,}"
    elif r['group'] == 'TMR':
        label = 'step ' + str(r['force']['step_from_path'])
    fig.suptitle(key+'    ·    '+name+'    /    '+label,fontsize=13,fontweight='bold')
    for j,z in enumerate(['near','far']):
        x,y=a[z+'_x'],a[z+'_y']
        for k,var in enumerate(cols):
            axis=ax[j,k];val=a[z+'_'+var]
            axis.set_title(z.capitalize()+'   ·   '+names[var],fontsize=10)
            axis.set_aspect('equal',adjustable='box')
            if np.isfinite(val).any():
                lo,hi=np.nanpercentile(val,[1,99])
                if hi==lo:lo,hi=val.min(),val.max()
                if hi==lo:lo,hi=lo-1e-12,hi+1e-12
                m=axis.scatter(x,y,c=val,cmap='viridis' if var not in ('v','p') else 'coolwarm',s=3 if len(x)>6000 else 6,linewidths=0,vmin=lo,vmax=hi)
                cb=fig.colorbar(m,ax=axis,orientation='horizontal',pad=.03,aspect=30,fraction=.055,extend='both',ticks=[lo,(lo+hi)/2,hi],format=FormatStrFormatter('%.3g'))
                cb.ax.tick_params(labelsize=7)
            else:
                axis.scatter(x,y,c='#b6c1ca',s=1,linewidths=0)
                axis.text(.5,.5,'All predictions nonfinite',ha='center',transform=axis.transAxes,color='#902b28',bbox={'color':'white'})
            axis.set_xlabel('x/c');axis.set_ylabel('y/c' if k==0 else '')
            axis.xaxis.set_major_locator(MaxNLocator(4));axis.yaxis.set_major_locator(MaxNLocator(4))
            axis.tick_params(labelsize=8)
    save(fig,f)
    print(key,flush=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", required=True, type=Path, help="directory containing giannakos/")
    parser.add_argument("--output", type=Path, default=ROOT / "reproduced")
    parser.add_argument("--case", help="one case ID, default all")
    parser.add_argument("--check-only", action="store_true", help="verify statistics without rendering")
    args = parser.parse_args()
    cases = sorted(ROOT.glob("models/*/*/result.json"))
    if args.case:
        cases = [path for path in cases if path.parent.name == args.case]
        if not cases:
            parser.error("Unknown case")
    if not args.check_only:
        args.output.mkdir(exist_ok=True, parents=True)
    for result in cases:
        fields = load_fields(result.parent, args.archive)
        if not args.check_only:
            gallery(json.loads(result.read_text(encoding="utf-8")), fields, args.output)
    print("Verified field statistics for", len(cases), "cases.")
