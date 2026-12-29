"""crain.py IN OUT : rain on the lens of a moving camera, soft glow, grade. 2D, for tests"""
import sys, glob, os; from concurrent.futures import ThreadPoolExecutor; import numpy as np; from PIL import Image, ImageDraw, ImageFilter
os.makedirs(sys.argv[2], exist_ok=True)
def one(f):
    i = int(os.path.basename(f)[:3]); im = Image.open(f).convert('RGB').resize((540, 960), 3); g = np.random.default_rng(i); L = Image.new('L', (1080, 1920)); d = ImageDraw.Draw(L); c = np.array([540, 760.])
    for _ in range(330): p = g.random(2)*(1080, 1920); v = (p-c)/900; k = g.random()**2; q = p+(v*110+np.array([6, 46]))*(.35+k); d.line([*p, *q], fill=int(28+85*k), width=1+int(k > .8))
    a = np.asarray(im, 'f4')/255; n = np.asarray(L.resize((540, 960), 1).filter(ImageFilter.GaussianBlur(.5)), 'f4')[..., None]/255; b = np.asarray(Image.fromarray((np.clip(a-.62, 0, 1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(9)), 'f4')/255
    a = a**.90; a = a+b*.5+n*np.array([.55, .66, .78]); a = a+g.normal(size=(960, 540, 1))*.012; Image.fromarray((np.clip(a, 0, 1)*255).astype('u1')).save(sys.argv[2]+'/'+os.path.basename(f), compress_level=1)
with ThreadPoolExecutor(6) as e: list(e.map(one, sorted(glob.glob(sys.argv[1]+'/[0-9][0-9][0-9].png'))))
