"""Bake dry-to-wet stone masks around the exact visible runnel mesh."""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image

from court_paving import read_surface
from courtyard_apron_basins import MESH_ORIGIN_X
from courtyard_apron_water import stone_grid
from courtyard_apron_runoff import smooth

ROOT = Path(__file__).resolve().parent
SIZE = (512,128)
# World metres, ordered X min/max followed by Y min/max.
BOUNDS = (14.20,24.80,.48,3.10)


def build(source="CourtyardStoneRunnel", destination="CourtyardRunnelDampMask"):
    width, height = SIZE
    x0,x1,y0,y1 = BOUNDS
    dx,dy = (x1-x0)/width,(y1-y0)/height
    x=x0+(np.arange(width)+.5)*dx
    y=y0+(np.arange(height)+.5)*dy
    points, faces, _, colors = read_surface(ROOT/f"{source}.glb")
    # Use the same rasteriser as the water builder, with alpha as sample height.
    source=points.copy()
    source[:,1]=colors[:,3]
    alpha=np.nan_to_num(stone_grid(source,faces,y,MESH_ORIGIN_X-x[::-1]))[::-1].T
    water=alpha>.27
    radius=.33
    rows,cols=int(np.ceil(radius/dy)),int(np.ceil(radius/dx))
    padded=np.pad(water,((rows,rows),(cols,cols)))
    distance=np.full(water.shape,radius)
    for j in range(-rows,rows+1):
        for i in range(-cols,cols+1):
            metres=np.hypot(i*dx,j*dy)
            if metres>=radius:
                continue
            overlap=padded[rows+j:rows+j+height,cols+i:cols+i+width]
            np.minimum(distance,metres,out=distance,where=overlap)
    x_grid,y_grid=np.meshgrid(x,y)
    breath=.82+.18*np.sin(33*x_grid+16*y_grid)*np.sin(20*x_grid-41*y_grid)
    damp=(1.-smooth((distance-.022)/.30))*breath
    exposed=damp*(1.-smooth((alpha-.20)/.48))
    seam=exposed*smooth((.18-distance)/.14)
    image=np.rint(np.clip(np.stack((exposed,seam,alpha),axis=-1),0,1)*255).astype(np.uint8)
    Image.fromarray(image).save(ROOT/f"{destination}.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pockets", action="store_true", help="Build the damp margin for the separated pools.")
    if parser.parse_args().pockets:
        build("CourtyardStonePockets", "CourtyardStonePocketsDampMask")
    else:
        build()
