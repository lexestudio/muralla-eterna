// Respaldo local generado con ACTUALIZAR_STATS.bat (desde Google Sheets o estadisticas.xlsx).
// El juego usa la hoja de Google en vivo; esto solo se usa sin internet. No lo edites a mano.
window.STATS = {
 "eras": [
  {
   "name": "Edad de Piedra",
   "xpNext": 900.0,
   "baseHp": 600.0,
   "goldPerSec": 2.2,
   "aiXpPerSec": 1.5
  },
  {
   "name": "Edad de Hierro",
   "xpNext": 4000.0,
   "baseHp": 1100.0,
   "goldPerSec": 4.84,
   "aiXpPerSec": 3.3
  },
  {
   "name": "Era de la Pólvora",
   "xpNext": 14000.0,
   "baseHp": 1900.0,
   "goldPerSec": 10.56,
   "aiXpPerSec": 7.2
  },
  {
   "name": "Era Futura",
   "xpNext": null,
   "baseHp": 3200.0,
   "goldPerSec": 22.0,
   "aiXpPerSec": 15.0
  }
 ],
 "units": [
  [
   {
    "name": "Garrotero",
    "hp": 60.0,
    "dmg": 11.0,
    "aps": 1.11,
    "def": 0.1,
    "range": 6.0,
    "speed": 46.0,
    "cost": 15,
    "train": 1.0
   },
   {
    "name": "Hondero",
    "hp": 42.0,
    "dmg": 8.0,
    "aps": 0.87,
    "def": 0.0,
    "range": 150.0,
    "speed": 42.0,
    "cost": 25,
    "train": 1.3
   },
   {
    "name": "Jinete de Raptor",
    "hp": 240.0,
    "dmg": 26.0,
    "aps": 0.71,
    "def": 0.25,
    "range": 8.0,
    "speed": 36.0,
    "cost": 100,
    "train": 3.0
   },
   {
    "name": "Cargapiedras",
    "hp": 160.0,
    "dmg": 5.0,
    "aps": 0.67,
    "def": 0.4,
    "range": 6.0,
    "speed": 34.0,
    "cost": 60,
    "train": 2.0
   }
  ],
  [
   {
    "name": "Espadachín",
    "hp": 138.0,
    "dmg": 25.3,
    "aps": 1.11,
    "def": 0.1,
    "range": 6.0,
    "speed": 48.0,
    "cost": 33,
    "train": 1.0
   },
   {
    "name": "Arquero",
    "hp": 97.0,
    "dmg": 18.4,
    "aps": 0.87,
    "def": 0.0,
    "range": 165.0,
    "speed": 44.0,
    "cost": 55,
    "train": 1.3
   },
   {
    "name": "Caballero",
    "hp": 552.0,
    "dmg": 59.8,
    "aps": 0.71,
    "def": 0.25,
    "range": 8.0,
    "speed": 38.0,
    "cost": 220,
    "train": 3.0
   },
   {
    "name": "Escudero",
    "hp": 368.0,
    "dmg": 11.5,
    "aps": 0.67,
    "def": 0.4,
    "range": 6.0,
    "speed": 36.0,
    "cost": 132,
    "train": 2.0
   }
  ],
  [
   {
    "name": "Granadero",
    "hp": 312.0,
    "dmg": 57.2,
    "aps": 1.11,
    "def": 0.1,
    "range": 6.0,
    "speed": 50.0,
    "cost": 72,
    "train": 1.0
   },
   {
    "name": "Mosquetero",
    "hp": 218.0,
    "dmg": 41.6,
    "aps": 0.87,
    "def": 0.0,
    "range": 180.0,
    "speed": 46.0,
    "cost": 120,
    "train": 1.3
   },
   {
    "name": "Cañón Móvil",
    "hp": 1248.0,
    "dmg": 135.2,
    "aps": 0.71,
    "def": 0.25,
    "range": 110.0,
    "speed": 40.0,
    "cost": 480,
    "train": 3.0
   },
   {
    "name": "Coracero",
    "hp": 832.0,
    "dmg": 26.0,
    "aps": 0.67,
    "def": 0.4,
    "range": 6.0,
    "speed": 38.0,
    "cost": 288,
    "train": 2.0
   }
  ],
  [
   {
    "name": "Soldado de Plasma",
    "hp": 690.0,
    "dmg": 126.5,
    "aps": 1.11,
    "def": 0.1,
    "range": 6.0,
    "speed": 52.0,
    "cost": 150,
    "train": 1.0
   },
   {
    "name": "Tirador Láser",
    "hp": 483.0,
    "dmg": 92.0,
    "aps": 0.87,
    "def": 0.0,
    "range": 195.0,
    "speed": 48.0,
    "cost": 250,
    "train": 1.3
   },
   {
    "name": "Mecha",
    "hp": 2760.0,
    "dmg": 299.0,
    "aps": 0.71,
    "def": 0.25,
    "range": 70.0,
    "speed": 42.0,
    "cost": 1000,
    "train": 3.0
   },
   {
    "name": "Guardián Blindado",
    "hp": 1840.0,
    "dmg": 57.5,
    "aps": 0.67,
    "def": 0.4,
    "range": 6.0,
    "speed": 40.0,
    "cost": 600,
    "train": 2.0
   }
  ]
 ],
 "turrets": [
  {
   "name": "Lanzarrocas",
   "dmg": 13.0,
   "aps": 0.62,
   "range": 320.0,
   "cost": 110
  },
  {
   "name": "Ballesta",
   "dmg": 29.9,
   "aps": 0.68,
   "range": 345.0,
   "cost": 242
  },
  {
   "name": "Cañón de Muralla",
   "dmg": 67.6,
   "aps": 0.74,
   "range": 370.0,
   "cost": 528
  },
  {
   "name": "Torre Láser",
   "dmg": 149.5,
   "aps": 0.81,
   "range": 395.0,
   "cost": 1100
  }
 ],
 "specials": [
  {
   "name": "Lluvia de Rocas",
   "dmg": 45.0,
   "count": 14,
   "radius": 42.0,
   "cd": 45.0
  },
  {
   "name": "Flechas de Fuego",
   "dmg": 103.5,
   "count": 14,
   "radius": 42.0,
   "cd": 45.0
  },
  {
   "name": "Bombardeo",
   "dmg": 234.0,
   "count": 14,
   "radius": 42.0,
   "cd": 45.0
  },
  {
   "name": "Rayo Orbital",
   "dmg": 517.5,
   "count": 14,
   "radius": 42.0,
   "cd": 45.0
  }
 ],
 "diff": {
  "facil": {
   "name": "Fácil",
   "inc": 0.6,
   "xp": 0.5,
   "thinkMin": 1.6,
   "thinkMax": 2.8,
   "special": false,
   "armor": false
  },
  "normal": {
   "name": "Normal",
   "inc": 1.3,
   "xp": 1.0,
   "thinkMin": 1.0,
   "thinkMax": 2.0,
   "special": true,
   "armor": true
  },
  "dificil": {
   "name": "Difícil",
   "inc": 2.4,
   "xp": 1.7,
   "thinkMin": 0.6,
   "thinkMax": 1.3,
   "special": true,
   "armor": true
  }
 },
 "general": {
  "startGold": 175.0,
  "killGold": 1.15,
  "killXp": 2.5,
  "timeLimit": 600.0,
  "sudden": 120.0,
  "suddenMult": 2.0,
  "armorStep": 0.05,
  "armorCost": [
   150,
   400,
   900
  ],
  "ecoStep": 0.25,
  "ecoCost": [
   120,
   320,
   750
  ],
  "expStep": 0.25,
  "expCost": [
   120,
   320,
   750
  ],
  "meleePierce": 0.5,
  "meleeCritChance": 0.2,
  "meleeCritMult": 1.6,
  "rangedSnipeChance": 0.35,
  "heavySplashMult": 0.55,
  "heavyCleaveMult": 0.35,
  "tankRangedBlock": 0.25,
  "defCap": 0.6,
  "sellRefund": 0.5
 }
};
