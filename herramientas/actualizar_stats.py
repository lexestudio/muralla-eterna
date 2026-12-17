"""Genera stats.js (respaldo local del juego) a partir de la hoja de Google Sheets.

Si no hay internet, usa estadisticas.xlsx de la carpeta.
Uso: doble clic en ACTUALIZAR_STATS.bat (o: python herramientas/actualizar_stats.py)
"""
import json
import os
import sys
import tempfile
import urllib.request

SHEET_ID = '1FWLwxaesS_Hig7UdQOGCLfz9HVoYTmXW'

try:
    from openpyxl import load_workbook
except ImportError:
    print('Falta openpyxl. Instálalo con:  python -m pip install openpyxl')
    sys.exit(1)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX = os.path.join(ROOT, 'estadisticas.xlsx')
OUT = os.path.join(ROOT, 'stats.js')
errores = []


def num(ws, r, c, minimo=None, maximo=None, entero=False):
    v = ws.cell(row=r, column=c).value
    lugar = f"hoja '{ws.title}', celda {ws.cell(row=r, column=c).coordinate}"
    if isinstance(v, str):
        try:
            v = float(v.replace(',', '.').replace('%', '').strip())
        except ValueError:
            errores.append(f'{lugar}: "{v}" no es un número')
            return 0
    if not isinstance(v, (int, float)):
        errores.append(f'{lugar}: está vacía')
        return 0
    if minimo is not None and v < minimo:
        errores.append(f'{lugar}: {v} es menor que {minimo}')
    if maximo is not None and v > maximo:
        errores.append(f'{lugar}: {v} es mayor que {maximo}')
    return int(round(v)) if entero else float(v)


def pct(ws, r, c, maximo=0.95):
    v = num(ws, r, c, 0)
    if v > 1:  # escribieron 40 en vez de 40%
        v = v / 100
    if v > maximo:
        errores.append(f"hoja '{ws.title}', celda {ws.cell(row=r, column=c).coordinate}: {v:.0%} es demasiado (máx. {maximo:.0%})")
    return round(v, 4)


def texto(ws, r, c):
    v = ws.cell(row=r, column=c).value
    if v is None or str(v).strip() == '':
        errores.append(f"hoja '{ws.title}', celda {ws.cell(row=r, column=c).coordinate}: el nombre está vacío")
        return '?'
    return str(v).strip()


def si_no(ws, r, c):
    v = str(ws.cell(row=r, column=c).value or '').strip().lower()
    if v in ('sí', 'si', 's', 'yes', 'y', '1', 'true', 'verdadero'):
        return True
    if v in ('no', 'n', '0', 'false', 'falso'):
        return False
    errores.append(f"hoja '{ws.title}', celda {ws.cell(row=r, column=c).coordinate}: escribe Sí o No")
    return False


def descargar_google():
    url = f'https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=xlsx'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read()
    if not data.startswith(b'PK'):
        raise ValueError('la respuesta no es un Excel (¿la hoja sigue compartida con "cualquier persona con el enlace"?)')
    tmp = os.path.join(tempfile.gettempdir(), 'muralla_eterna_stats.xlsx')
    with open(tmp, 'wb') as f:
        f.write(data)
    return tmp


def main():
    origen = None
    try:
        origen = descargar_google()
        print('Leyendo la hoja de Google Sheets...')
    except Exception as e:
        print(f'No pude descargar la hoja de Google ({e}).')
        if not os.path.exists(XLSX):
            print('Tampoco encuentro estadisticas.xlsx en', ROOT)
            return 1
        print('Uso estadisticas.xlsx de la carpeta.')
        origen = XLSX
    try:
        wb = load_workbook(origen, data_only=True)
    except PermissionError:
        print('No puedo abrir el Excel. Ciérralo (o guárdalo) e intenta de nuevo.')
        return 1

    ws = wb['Eras']
    eras = []
    for e in range(4):
        r = e + 2
        eras.append({
            'name': texto(ws, r, 2),
            'xpNext': num(ws, r, 3, 1) if e < 3 else None,
            'baseHp': num(ws, r, 4, 1),
            'goldPerSec': num(ws, r, 5, 0),
            'aiXpPerSec': num(ws, r, 6, 0),
        })
    for e in range(2):
        if eras[e]['xpNext'] and eras[e + 1]['xpNext'] and eras[e + 1]['xpNext'] <= eras[e]['xpNext']:
            errores.append(f"hoja 'Eras': la XP de la era {e + 2} debe ser mayor que la de la era {e + 1} (es acumulada)")

    ws = wb['Guerreros']
    units = []
    for e in range(4):
        fila = []
        for t in range(4):
            r = 2 + e * 4 + t
            fila.append({
                'name': texto(ws, r, 3),
                'hp': num(ws, r, 4, 1),
                'dmg': num(ws, r, 5, 0),
                'aps': num(ws, r, 6, 0.05, 20),
                'def': pct(ws, r, 7),
                'range': num(ws, r, 8, 1, 1000),
                'speed': num(ws, r, 9, 1, 500),
                'cost': num(ws, r, 10, 0, entero=True),
                'train': num(ws, r, 11, 0.1),
            })
        units.append(fila)

    ws = wb['Torretas']
    turrets = [{
        'name': texto(ws, e + 2, 2), 'dmg': num(ws, e + 2, 3, 0), 'aps': num(ws, e + 2, 4, 0.05, 20),
        'range': num(ws, e + 2, 5, 1, 1200), 'cost': num(ws, e + 2, 6, 0, entero=True)} for e in range(4)]

    ws = wb['Especiales']
    specials = [{
        'name': texto(ws, e + 2, 2), 'dmg': num(ws, e + 2, 3, 0), 'count': num(ws, e + 2, 4, 1, 100, entero=True),
        'radius': num(ws, e + 2, 5, 1, 600), 'cd': num(ws, e + 2, 6, 1)} for e in range(4)]

    ws = wb['Dificultad']
    diff = {}
    for i, key in enumerate(['facil', 'normal', 'dificil']):
        r = i + 2
        diff[key] = {
            'name': texto(ws, r, 1), 'inc': num(ws, r, 2, 0), 'xp': num(ws, r, 3, 0),
            'thinkMin': num(ws, r, 4, 0.1), 'thinkMax': num(ws, r, 5, 0.1),
            'special': si_no(ws, r, 6), 'armor': si_no(ws, r, 7)}
        if diff[key]['thinkMax'] < diff[key]['thinkMin']:
            errores.append(f"hoja 'Dificultad', fila {r}: el máximo debe ser mayor o igual que el mínimo")

    ws = wb['General']
    g = {}
    for r in range(2, ws.max_row + 1):
        k = ws.cell(row=r, column=1).value
        if k:
            g[str(k).strip()] = r

    def gnum(label, **kw):
        if label not in g:
            errores.append(f"hoja 'General': falta la fila '{label}'")
            return 0
        return num(ws, g[label], 2, **kw)

    def gpct(label):
        if label not in g:
            errores.append(f"hoja 'General': falta la fila '{label}'")
            return 0
        return pct(ws, g[label], 2, 1)

    def gnum_opt(label, default, **kw):
        return num(ws, g[label], 2, **kw) if label in g else default

    def gpct_opt(label, default):
        return pct(ws, g[label], 2, 5) if label in g else default

    general = {
        'startGold': gnum('Oro inicial', minimo=0),
        'killGold': gnum('Oro por baja (× costo)', minimo=0),
        'killXp': gnum('XP por baja (× costo)', minimo=0),
        'timeLimit': gnum('Duración de la partida (seg)', minimo=30),
        'sudden': gnum('Muerte súbita: últimos (seg)', minimo=0),
        'suddenMult': gnum('Muerte súbita: multiplicador de daño', minimo=1),
        'armorStep': gpct('Armadura: defensa por nivel'),
        'armorCost': [gnum(f'Armadura: costo nivel {i}', minimo=0, entero=True) for i in (1, 2, 3)],
        'ecoStep': gpct_opt('Economía: bono por nivel', 0.25),
        'ecoCost': [gnum_opt(f'Economía: costo nivel {i}', d, minimo=0, entero=True) for i, d in ((1, 120), (2, 320), (3, 750))],
        'expStep': gpct_opt('Experiencia: bono por nivel', 0.25),
        'expCost': [gnum_opt(f'Experiencia: costo nivel {i}', d, minimo=0, entero=True) for i, d in ((1, 120), (2, 320), (3, 750))],
        'meleePierce': gpct_opt('Cuerpo a cuerpo: penetración de defensa', 0.5),
        'meleeCritChance': gpct_opt('Cuerpo a cuerpo: prob. crítico', 0.2),
        'meleeCritMult': gnum_opt('Cuerpo a cuerpo: mult. crítico', 1.6, minimo=1),
        'rangedSnipeChance': gpct_opt('Distancia: prob. tiro a retaguardia', 0.35),
        'heavySplashMult': gpct_opt('Pesado: daño en área (eras 3-4)', 0.55),
        'heavyCleaveMult': gpct_opt('Pesado: daño hendidura (eras 1-2)', 0.35),
        'tankRangedBlock': gpct_opt('Tanque: reducción contra proyectiles', 0.25),
        'defCap': gpct('Defensa máxima'),
        'sellRefund': gpct('Reembolso al vender torreta'),
    }

    if errores:
        print('No se generó stats.js porque hay errores en el Excel:\n')
        for e in errores:
            print('  -', e)
        return 1

    data = {'eras': eras, 'units': units, 'turrets': turrets, 'specials': specials, 'diff': diff, 'general': general}
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('// Respaldo local generado con ACTUALIZAR_STATS.bat (desde Google Sheets o estadisticas.xlsx).\n')
        f.write('// El juego usa la hoja de Google en vivo; esto solo se usa sin internet. No lo edites a mano.\n')
        f.write('window.STATS = ')
        f.write(json.dumps(data, ensure_ascii=False, indent=1))
        f.write(';\n')
    print('Listo: stats.js (respaldo sin internet) actualizado.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
