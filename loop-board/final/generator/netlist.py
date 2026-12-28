# Single source of truth: refs, values, footprints, pin->net
FP = '/usr/share/kicad/footprints/'
R10='Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal'
R7='Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal'
C_FILM15='Capacitor_THT:C_Rect_L16.5mm_W7.0mm_P15.00mm_MKT'
C_FILM75='Capacitor_THT:C_Rect_L10.0mm_W4.0mm_P7.50mm_MKS4'
C_ELEC='Capacitor_THT:CP_Radial_D13.0mm_P5.00mm'
C_CER='Capacitor_THT:C_Disc_D7.5mm_W5.0mm_P5.00mm'
DZ='Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal'
TO92='Package_TO_SOT_THT:TO-92_Inline_Wide'
POT='Potentiometer_THT:Potentiometer_Bourns_3296W_Vertical'
PAD='TestPoint:TestPoint_THTPad_D2.5mm_Drill1.2mm'
# ref: (symbol, value, footprint, {pin: net})
PARTS = {
 'C21': ('C','0.1uF 630V film',C_FILM15,{'1':'A','2':'N0'}),
 'R22': ('R','100K',R7,{'1':'N0','2':'SEND'}),
 'R23': ('R','10K',R7,{'1':'SEND','2':'N3'}),
 'RV6': ('R_Potentiometer','100K trimmer',POT,{'1':'N3','2':'N3','3':'GND'}),
 'C22A':('C','0.022uF 400V film',C_FILM75,{'1':'RET','2':'N2'}),
 'C22B':('C','0.022uF 400V film',C_FILM75,{'1':'RET','2':'N2'}),
 'RV7': ('R_Potentiometer','200K trimmer',POT,{'1':'N2','2':'WIPE','3':'VBIAS'}),
 'R24': ('R','22K',R7,{'1':'WIPE','2':'GATE'}),
 'Q1':  ('Q_NMOS_Depletion_SGD','LND150N3-G',TO92,{'1':'SRC','2':'GATE','3':'DRN'}),
 'R25': ('R','10K',R7,{'1':'SRC','2':'GND'}),
 'R26': ('R','47K',R10,{'1':'DRN','2':'LRAIL'}),
 'C23A':('C','0.022uF 400V film',C_FILM75,{'1':'DRN','2':'S5IN'}),
 'C23B':('C','0.022uF 400V film',C_FILM75,{'1':'DRN','2':'S5IN'}),
 'R27': ('R','2M',R7,{'1':'S5IN','2':'GND'}),
 'R28': ('R','22K',R10,{'1':'RAIL','2':'LRAIL'}),
 'C24': ('C_Polarized','22uF 400V',C_ELEC,{'1':'LRAIL','2':'GND'}),
 'R29A':('R','2M',R10,{'1':'LRAIL','2':'MID'}),
 'R29B':('R','2M',R10,{'1':'MID','2':'VBIAS'}),
 'R30': ('R','47K',R7,{'1':'VBIAS','2':'GND'}),
 'C25': ('C','10uF',C_CER,{'1':'VBIAS','2':'GND'}),
 'D3':  ('D_Zener','4.7V',DZ,{'1':'VBIAS','2':'GND'}),
 'J_A':   ('Conn_01x01','A  (S2 pin 2 and S5 OUT)',PAD,{'1':'A'}),
 'J_SEND1':('Conn_01x01','SEND to J4 tip',PAD,{'1':'SEND'}),
 'J_SEND2':('Conn_01x01','SEND to J5 TN',PAD,{'1':'SEND'}),
 'J_RET': ('Conn_01x01','RETURN from J5 tip',PAD,{'1':'RET'}),
 'J_S5IN':('Conn_01x01','to S5 IN',PAD,{'1':'S5IN'}),
 'J_RAIL':('Conn_01x01','preamp rail (C1 node)',PAD,{'1':'RAIL'}),
 'J_GND1':('Conn_01x01','GND to master pot G',PAD,{'1':'GND'}),
 'J_GND2':('Conn_01x01','GND to jack sleeves',PAD,{'1':'GND'}),
}
HT_NETS=['RAIL','LRAIL','DRN','MID']
