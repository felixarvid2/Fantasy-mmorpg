"""Contact sheet for art review: python preview.py OUT.png name:sex:anim:frame:dir ..."""
import sys
from heroes import *
if __name__ == "__main__":
    out, specs = sys.argv[1], sys.argv[2:]
    ys = yaws(); jobs = []
    for s in specs:
        n, sex, a, i, d = s.split(":")
        jobs.append((n, sex, a, int(i), int(d), ys[int(d)]))
    ims = [to_rgba(im, palette(LOOKS[j[0]])) for j, im in parallel(frame_job, jobs)]
    cols = 6; W_, H_ = CELL
    sh = Image.new("RGBA", (W_ * cols, H_ * ((len(ims) + cols - 1) // cols)), (88, 116, 84, 255))
    for k, im in enumerate(ims):
        sh.alpha_composite(im, (k % cols * W_, k // cols * H_))
    sh.resize((sh.width * 2, sh.height * 2), Image.NEAREST).save(out)
