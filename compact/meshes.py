"""Write disposable meshes for the studio render."""
from camera import assembly
from pathlib import Path
import sys

folder = Path(sys.argv[1])
folder.mkdir(exist_ok=True)
for name, solid in assembly().items():
    solid.exportStl(str(folder/(name+".stl")),angularTolerance=.08)
