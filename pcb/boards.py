"""部品の位置と結線（80x50mm）。x/y はフットプリントの原点（多くは1番ピン）、左上が原点。結線は circuit.py と照合する。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from circuit import PARTS, PIN
FP = {
    'DCJACK': ('Connector_BarrelJack', 'BarrelJack_Horizontal'),
    'AJACK': ('Connector_Audio', 'Jack_3.5mm_CUI_SJ1-3523N_Horizontal'),   # mkpcb.py が PJ-307 用の穴に直す
    'R': ('Resistor_THT', 'R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal'),
    'CD': ('Capacitor_THT', 'C_Disc_D5.0mm_W2.5mm_P5.00mm'),
    'CP63': ('Capacitor_THT', 'CP_Radial_D6.3mm_P2.50mm'),
    'CP8': ('Capacitor_THT', 'CP_Radial_D8.0mm_P3.50mm'),
    'CP10': ('Capacitor_THT', 'CP_Radial_D10.0mm_P5.00mm'),
    'L10': ('Inductor_THT', 'L_Radial_D10.0mm_P5.00mm_Fastron_07P'),
    'TO92': ('Package_TO_SOT_THT', 'TO-92_Inline_Wide'),
    'POT': ('Potentiometer_THT', 'Potentiometer_Alps_RK09K_Single_Vertical'),
    'H1': ('Connector_PinHeader_2.54mm', 'PinHeader_1x01_P2.54mm_Vertical'),
    'H2': ('Connector_PinHeader_2.54mm', 'PinHeader_1x02_P2.54mm_Vertical'),
    'H4': ('Connector_PinHeader_2.54mm', 'PinHeader_1x04_P2.54mm_Vertical'),
    'TIE': ('MountingHole', 'MountingHole_2.2mm_M2'),
    'MH': ('MountingHole', 'MountingHole_3.2mm_M3'),
}
MH = [('H1', 'MH', 'M3', 3.5, 3.5, 0, {}), ('H2', 'MH', 'M3', 76.5, 3.5, 0, {}), ('H3', 'MH', 'M3', 3.5, 46.5, 0, {}), ('H4', 'MH', 'M3', 76.5, 46.5, 0, {})]
# ref: (フットプリント, x, y, 回転, {パッド: ピン名})
two = {'1': '1', '2': '2'}; pol = {'1': '+', '2': '-'}; ecb = {'1': 'E', '2': 'C', '3': 'B'}
PLACE = {
    # 左下: 電源の入口とノイズ止め（アンテナからいちばん遠い所）
    'J1': ('DCJACK', 14.5, 35.5, 0, {'1': '+', '2': '-'}), 'C1': ('CD', 9.6, 45.2, 0, two), 'L1': ('L10', 19.5, 33.9, 0, two), 'L2': ('L10', 19.5, 44.5, 0, two),
    'C2': ('CD', 29.6, 37.9, 270, two), 'R1': ('R', 29.5, 34.0, 0, two), 'C3': ('CP10', 34.8, 42.5, 0, pol), 'C4': ('CD', 44.3, 38.4, 270, two),
    'R2': ('R', 43.6, 34.0, 0, two), 'C5': ('CP8', 48.6, 40.0, 0, pol), 'C6': ('CD', 47.6, 47.0, 0, two),
    # 左上: イヤホン
    'J2': ('AJACK', 6.3, 20.0, 270, {'S': 'G', 'T': 'L', 'R': 'R'}), 'C11': ('CP63', 19.6, 10.0, 180, pol), 'VR1': ('POT', 20.0, 27.4, 90, {'1': '3', '2': '2', '3': '1'}),
    'EARTH': ('H1', 9.5, 4.0, 0, {'1': '1'}), 'C12': ('CD', 13.5, 4.0, 0, {'1': '2', '2': '1'}),
    # 中央から右: 受信部
    'Q3': ('TO92', 31.0, 17.0, 0, ecb), 'C10': ('CD', 31.0, 21.0, 0, {'1': '2', '2': '1'}), 'C9': ('CD', 31.0, 24.3, 0, {'1': '2', '2': '1'}),
    'R5': ('R', 31.0, 27.8, 0, {'1': '2', '2': '1'}), 'R7': ('R', 31.0, 30.9, 0, {'1': '2', '2': '1'}), 'Q2': ('TO92', 39.5, 17.0, 0, ecb), 'C8': ('CP63', 39.4, 22.5, 0, pol),
    'Q1': ('TO92', 50.0, 17.0, 0, ecb), 'C7': ('CD', 49.5, 21.4, 0, {'1': '2', '2': '1'}), 'R3': ('R', 45.3, 24.6, 0, two), 'R4': ('R', 45.0, 27.7, 0, two), 'R6': ('R', 45.0, 30.8, 0, {'1': '2', '2': '1'}),
    'ANT': ('H4', 61.5, 16.5, 90, {'1': 'S1', '2': 'S2', '3': 'GND', '4': 'HOT'}), 'VC1': ('H2', 74.0, 16.5, 90, two),
}
OTHER = {'J1': 'DC 9-12V', 'J2': 'イヤホン', 'EARTH': 'アース', 'ANT': 'バーアンテナ', 'VC1': 'ポリバリコン 260pF'}
parts = [(r, k, OTHER.get(r) or PARTS[r][0], x, y, a, {pad: PIN[f'{r}.{p}'] for pad, p in m.items()}) for r, (k, x, y, a, m) in PLACE.items()]
used = [f'{r}.{p}' for r, v in PLACE.items() for p in v[4].values()]
assert sorted(used) == sorted(PIN), set(used) ^ set(PIN)
TIE = [(f'T{i+1}', 'TIE', '結束バンド', x, y, 0, {}) for i, (x, y) in enumerate(((28, 1.9), (28, 11.6), (68, 1.9), (68, 11.6)))]
BOARDS = {'radio': {'ref_center': True, 'power': ['VINP', 'VINM', 'VA', 'VB', 'GND'], 'parts': MH + TIE + parts,
    'refpos': {'L1': (22.0, 30.6), 'L2': (22.0, 41.2), 'J1': (4.5, 35.5), 'J2': (4.0, 26.2), 'EARTH': None, 'C11': (22.9, 13.6)},
    'keepout': [(23.0, 0.0, 73.0, 14.0, True), (0.0, 28.5, 18.3, 50.0, False)],   # アンテナの下は銅箔なし / 電源の入口はGNDベタなし
    'outline': [('アンテナ 50x8mm', 23.0, 2.8, 73.0, 10.8), ('ポリバリコン', 57.5, 20.5, 78.5, 41.5)],
    'silk': [('AMラジオ', 65.0, 44.6, 1.2), ('2SC1815 x3', 65.0, 47.0, 1.0), ('DC 9-12V', 5.2, 28.4, 0.9), ('PHONES', 4.6, 11.6, 0.9), ('EARTH', 10.0, 1.5, 0.8),
             ('S1', 61.5, 19.2, 0.8), ('S2', 64.0, 19.2, 0.8), ('G', 66.6, 19.2, 0.8), ('HOT', 69.4, 19.2, 0.8), ('VC', 73.9, 19.2, 0.8), ('G', 76.5, 19.2, 0.8)]}}
