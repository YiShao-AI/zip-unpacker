#!/usr/bin/env python3
"""Spanned-zip fixtures for FormatTests (needs Info-ZIP `zip`). Baidu uploads cut a zip into
x.z01, x.z02 … x.zip and rename the last part (x.zi删除p) so the drive doesn't flag it.
  span.z01, span.zlast   one set, last part under a neutral name (the test gives it real names)
  zip-with-spanned.zip   that set inside a plain zip as 11月/11月.z01 + 11月/11月.zi删除p (the layout seen 2026-12-18)
"""
import os, random, shutil, subprocess, sys, tempfile, zipfile
out = sys.argv[1]
random.seed(7)
clip = bytes(random.getrandbits(8) for _ in range(100 * 1024))
work = tempfile.mkdtemp()
os.makedirs(os.path.join(work, 'src', '11月'))
open(os.path.join(work, 'src', '11月', '11月.mp4'), 'wb').write(clip)
open(os.path.join(out, 'spanclip.bin'), 'wb').write(clip)
subprocess.run(['zip', '-q', '-X', '-r', '-s', '64k', os.path.join(work, 'span.zip'), '11月'], cwd=os.path.join(work, 'src'), check=True)
assert sorted(os.listdir(work)) == ['span.z01', 'span.zip', 'src'], os.listdir(work)
shutil.copy(os.path.join(work, 'span.z01'), os.path.join(out, 'span.z01'))
shutil.copy(os.path.join(work, 'span.zip'), os.path.join(out, 'span.zlast'))
with zipfile.ZipFile(os.path.join(out, 'zip-with-spanned.zip'), 'w', zipfile.ZIP_STORED) as z:
    z.write(os.path.join(work, 'span.z01'), '11月/11月.z01')
    z.write(os.path.join(work, 'span.zip'), '11月/11月.zi删除p')
shutil.rmtree(work)
