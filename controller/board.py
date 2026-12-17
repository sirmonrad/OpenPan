"""Generate the low-current user interface board with Debian KiCad 9."""
from pathlib import Path
import pcbnew as k

board = k.BOARD()
mm = k.FromMM
nets = {}
for name in ("GND", "3V3", "SDA", "SCL", "ISO", "F", "EC"):
    nets[name] = k.NETINFO_ITEM(board, name)
    board.Add(nets[name])


def point(x, y):
    return k.VECTOR2I(mm(100+x), mm(80+y))


def add(lib, package, ref, x, y, signals=()):
    fp = k.FootprintLoad("/usr/share/kicad/footprints/"+lib+".pretty", package)
    fp.SetPosition(point(x, y))
    fp.SetReference(ref)
    fp.Reference().SetVisible(False)
    fp.Value().SetVisible(False)
    board.Add(fp)
    for pad in fp.Pads():
        if signals:
            pad.SetNet(nets[signals[int(pad.GetNumber())-1]])


def trace(signal, points, layer=k.F_Cu):
    for start, end in zip(points, points[1:]):
        line = k.PCB_TRACK(board)
        line.SetStart(point(*start))
        line.SetEnd(point(*end))
        line.SetLayer(layer)
        line.SetWidth(mm(.4))
        line.SetNet(nets[signal])
        board.Add(line)


def label(text, x, y):
    item = k.PCB_TEXT(board)
    item.SetText(text)
    item.SetPosition(point(x, y))
    item.SetTextSize(k.VECTOR2I(mm(.85), mm(.85)))
    item.SetTextThickness(mm(.15))
    item.SetLayer(k.F_SilkS)
    board.Add(item)


edge = k.PCB_SHAPE(board)
edge.SetShape(k.SHAPE_T_RECT)
edge.SetStart(point(0, 0))
edge.SetEnd(point(84, 38))
edge.SetWidth(mm(.1))
edge.SetLayer(k.Edge_Cuts)
board.Add(edge)
for i, (x, y) in enumerate(((4,4), (80,4), (4,34), (80,34))):
    add("MountingHole", "MountingHole_2.7mm_M2.5", "H"+str(i+1), x, y)

bus = ("GND", "3V3", "SDA", "SCL")
keys = ("GND", "ISO", "F", "EC")
for i, (x, y, role) in enumerate(((19,4,"PICO"), (19,10,"OLED"),
                                    (19,32,"LUX"), (40,5,"KEYS"))):
    ref = "J"+str(i+1)
    add("Connector_PinHeader_2.54mm", "PinHeader_1x04_P2.54mm_Vertical",
        ref, x, y, keys if i == 3 else bus)
    fp = board.FindFootprintByReference(ref)
    fp.SetOrientationDegrees(90)
    label(ref+" "+role, 10 if i == 1 else x+4, 10 if i == 1 else y-2.6)
    label("G I F E" if i == 3 else "G + D C", x+4, y+2.6)
for i, name in enumerate(bus):
    x = 19+2.54*i
    trace(name, [(x,4),(x,10),(x,32)])
trace("GND", [(19,4),(19,1),(35,1),(39,5),(40,5)], k.B_Cu)
trace("GND", [(40,5),(36,9),(36,24.25),(39.75,24.25)], k.B_Cu)
for i, name in enumerate(keys[1:]):
    x = 43+14*i
    add("Button_Switch_THT", "SW_PUSH_6mm_H13mm", "SW"+str(i+1),
        x-3.25, 19.75, (name, "GND"))
    label("SW"+str(i+1)+" "+name, x, 29)
    tx = 40+2.54*(i+1)
    turn = 15-i*4
    trace(name, [(tx,5),(tx,turn),(x+3.25,turn),(x+3.25,19.75),(x-3.25,19.75)])
    trace("GND", [(x-3.25,24.25),(x+3.25,24.25)], k.B_Cu)
    if i:
        trace("GND", [(x-10.75,24.25),(x-3.25,24.25)], k.B_Cu)
label("OPENPAN   /   UI  0.4", 59, 34)
k.SaveBoard(str(Path(__file__).with_name("panel.kicad_pcb")), board)
