"""Generate A4 1:1 inspection sheets. All layout coordinates in mm."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor

c=Canvas(str(Path(__file__).with_name('drawings.pdf')),pagesize=(297*mm,210*mm),invariant=True)
c.setTitle("OpenPan 0.7 | First article inspection")
ink='#173348'
orange='#A44218'
teal='#076562'


def txt(x,y,s,size=9,col=ink,bold=False,center=False):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size/mm)
    c.setFillColor(HexColor(col))
    (c.drawCentredString if center else c.drawString)(x,y,s)


def line(x,y,u,v,col=ink):
    c.setStrokeColor(HexColor(col))
    c.line(x,y,u,v)


def rect(x,y,w,h,r=0,col=ink):
    c.setStrokeColor(HexColor(col))
    c.roundRect(x-w/2,y-h/2,w,h,r)


def holes(x,y,xs,ys,d,seat=0):
    for i in xs:
        for j in ys:
            a,b=x+i,y+j
            c.setStrokeColor(HexColor(ink))
            c.circle(a,b,d/2)
            if seat:
                c.circle(a,b,seat/2)
            line(a-2,b,a+2,b,teal)
            line(a,b-2,a,b+2,teal)


def dim(x,y,w,label,up=False):
    c.saveState()
    c.translate(x,y)
    if up:
        c.rotate(90)
    line(0,0,w,0,teal)
    for i in (0,w):
        line(i,-2,i,2,teal)
    txt(w/2,1,label,8,teal,True,True)
    c.restoreState()


def notes(x,y,head,lines):
    txt(x,y,head,10,orange,True)
    for i,s in enumerate(lines):
        txt(x,y-6*(i+1),s,9)


def header(n,title):
    c.scale(mm,mm)
    c.setLineWidth(.23)
    txt(13,194,"OPENPAN    /    0.7      +      PROTOTYPE INSPECTION",10,teal,True)
    txt(13,181,title,22,ink,True)
    txt(259,193,"OP - 07 - 0"+str(n),10,ink,True)
    txt(222,181,"A4    /    1:1    /    mm    /    Sheet "+str(n)+" of 4",9)
    line(13,176,284,176)
    line(13,21,284,21)
    txt(13,13,"Print at actual size. Verify both scales. Use the STEP for full geometry. Do not drill from paper.",9,orange,True)
    dim(229,10,50,"50 mm check")
    dim(288,30,50,"50 mm check",True)


header(1,"Gate and pressure plate")
txt(18,164,"A03    /    Gate from film side",11,ink,True)
rect(72,119,79,47)
rect(72,119,65,24)
for s in (-1,1):
    rect(72,119+s*15.75,79,4.5,0,teal)
holes(72,119,[-36,36],[-20,20],3.3,5.7)
dim(32.5,149,79,"79")
dim(36,89,72,"72 centres")
dim(23,95.5,47,"47",True)
dim(120,99,40,"40 centres",True)
dim(39.5,119,65,"65 x 24 clear")
txt(158,164,"A04    /    Plate from film side",11,ink,True)
rect(211,119,76,33,2)
dim(173,143,76,"76")
dim(258,102.5,33,"33",True)
txt(211,118,"R2 corners   /   1.50 stock",9,ink,False,True)
notes(18,76,"Gate details",["3.00 stock. Centre the aperture on the hole pattern.",
    "4 x Ø3.30 through. Seat Ø5.70 x 1.50 deep from film side.",
    "Two reliefs 4.50 wide x 0.30 deep at Y = ±15.75.",
    "Retain the 1.50 lands next to both long aperture edges.",
    "Break burrs without rounding the image boundary.",
    "Inspect after finishing. No raised screw heads on the rails."])
notes(158,76,"Trial acceptance",["Aperture width and height ±0.05. Hole locations ±0.10.",
    "Target rail coplanarity within 0.02 and smooth edges.",
    "Plate flatness target 0.03. Polish the film contact face.",
    "The plate contact plane is 0.14 behind the rail datum",
    "for the assumed stock. Measure the actual film thickness.",
    "Check loaded film position at nine points on sheet 3."])
c.showPage()
header(2,"Lens board and donor stack")
rect(73,119,82,58,4)
holes(73,119,[-37,37],[-24,24],3.4)
holes(73,119,[0],[0],54)
dim(32,156,82,"82")
dim(36,83,74,"74 centres")
dim(23,90,58,"58",True)
dim(122,95,48,"48 centres",True)
txt(73,123,"Ø54 trial bore",9,ink,True,True)
txt(32,164,"B01    /    Front",10,ink,True)
txt(158,164,"B02    /    Axial section through centre",10,ink,True)
for z in (0,29,33,53.6,60.1):
    line(163+z,88,163+z,153,teal)
for s in (-1,1):
    rect(194,120+s*28.0,4,2)
    rect(206.3,120+s*29.5,20.6,5)
line(163,120,234,120)
dim(163,159,60.1,"60.10 trial register")
dim(196,82,20.6,"20.60")
txt(229,147,"+Z toward lens",9,teal,True)
txt(229,136,"Ø64 OD / Ø54 ID",9)
txt(229,128,"Datum Z = 0 at film",9)
txt(229,111,"Shim and receiver",9)
txt(229,105,"omitted pending fit",9)
notes(18,70,"Board",["4.00 stock, R4 corners. Four Ø3.40 holes at X = ±37, Y = ±24.",
    "Aim for ±0.10 hole location and within 0.02 face variation.",
    "Z = 29 body seat. Z = 33 outer board face.",
    "Verify the Ø54 throat against the actual rear element."])
notes(158,70,"Hold for donor measurements",["Blank length = measured register - 33 - shim - receiver stack.",
    "The 6.00 receiver and 0.50 shim are placeholders.",
    "The annulus extends 3 mm beyond the board at top and bottom.",
    "Use independent support. No structural joint is specified."])
c.showPage()
header(3,"Film-plane probe and bore coupon")
rect(74,119,82,58,4)
holes(74,119,[-37,37],[-24,24],3.4)
holes(74,119,[-28,0,28],[-9,0,9],5)
dim(46,156,56,"56 outer centres")
dim(125,110,18,"18",True)
dim(33,82,82,"82")
txt(22,165,"C01    /    Probe, front view",10,ink,True)
txt(157,165,"C01    /    Bore coupon, notch upper left",10,ink,True)
x,y=210,123
for (a,b),(d,e) in zip([(-35,6),(-32,6),(-32,9),(35,9),(35,-9),(-35,-9)],
                         [(-32,6),(-32,9),(35,9),(35,-9),(-35,-9),(-35,6)]):
    line(x+a,y+b,x+d,y+e)
for i,d in enumerate((1.5,1.6,1.7,1.9,2,2.1,2.3,2.5,2.7,3,3.4)):
    holes(x+6*i-30,y,[0],[0],d)
    txt(x+6*i-30,y-6,str(d),7,teal,False,True)
dim(175,142,70,"70")
dim(254,114,18,"18",True)
notes(17,70,"Probe",["Replace board with 82 x 58 x 5 plate. Same fixing pattern.",
    "9 x Ø5 access holes. X = -28, 0, 28. Y = -9, 0, 9.",
    "Nominal front reference Z = 34. Use an independent stand.",
    "Correct for measured local plate thickness and mounting tilt."])
notes(156,70,"Coupon",["4 thick. Ø values in drawing order. Pitch 6.",
    "Print in the same orientation and process as mating parts.",
    "Measure actual diameters with pins. Record lot and axis.",
    "Ream journals to the measured shaft fit. Avoid global scaling."])
c.showPage()
header(4,"Ground-glass carrier")
rect(119,123,168,62,2)
rect(119,123,78,36,2,teal)
rect(119,123,74,32)
rect(119,123,67,26)
holes(119,123,[-81,81],[-22,22],3.4)
dim(35,163,168,"168")
dim(38,85,162,"162 centres")
dim(26,92,62,"62",True)
dim(211,101,44,"44 centres",True)
txt(119,122,"67 x 26 clear",10,ink,True,True)
notes(220,154,"C01   /   Seat side",["4 thick rear plate.",
    "R2 outer corners.",
    "4 x Ø3.40 through.",
    "78 x 36 boss, R2.",
    "74 x 32 pocket.",
    "Seat plane Z = -3.",
    "Lip face Z = -1.6."])
notes(17,69,"Ground surface toward the lens",["C02 glass 73 x 31 x 2 nominal. Seat with compliant edge strips.",
    "Installed backing thickness = 3.00 minus actual glass thickness.",
    "Hold the glass securely by its edges. No adhesive on the rails.",
    "Mount without film. Confirm the ground surface sits at Z = 0."])
notes(156,69,"Acceptance before optical calibration",["Measure the ground face against the film rails across the gate.",
    "Reject rocking, bowed glass or plane transfer error above 0.02.",
    "Repeat after three removals. Check for light intrusion under a hood.",
    "The carrier replaces the complete door and pressure assembly."])
c.save()
