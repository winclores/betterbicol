import cairosvg, os
G="#1f7a4d"; GD="#0c3a25"; O="#f0873a"; OL="#f9b884"; CR="#fdf6ec"
CONE="M 8 404 Q 182 336 256 112 Q 330 336 504 404 Z"
def sq(bg, sun, cone, ring=None):
    r = f'<rect width="512" height="512" rx="104" fill="{bg}"/>'
    s = f'<circle cx="256" cy="168" r="132" fill="{sun}"/>'
    c = f'<path d="{CONE}" fill="{cone}"/>'
    base = f'<rect x="0" y="392" width="512" height="120" fill="{cone}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{r}{s}{c}{base}</svg>'
def circ(bg, sun, cone):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'
            f'<circle cx="256" cy="256" r="256" fill="{bg}"/><circle cx="256" cy="168" r="132" fill="{sun}"/>'
            f'<path d="{CONE}" fill="{cone}"/><rect x="0" y="392" width="512" height="120" fill="{cone}"/></svg>')
OPTS={
 "A-green-orange": sq(GD, O, CR),
 "B-cream-green":  sq(CR, O, G),
 "C-green-sun":    sq(G, OL, CR),
 "D-circle":       circ(GD, O, CR),
}
os.makedirs("out/fav",exist_ok=True)
for k,v in OPTS.items():
    open(f"out/fav/{k}.svg","w").write(v)
    for s in (512,64,32,16):
        cairosvg.svg2png(bytestring=v.encode(), write_to=f"out/fav/{k}-{s}.png",
                         output_width=s, output_height=s)
print("ok")
