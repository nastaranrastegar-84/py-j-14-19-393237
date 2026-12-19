


from shoro_file import shoroo_azmoon
from natije_file import namayesh_natije

soalha = [
    "1. Cheraghe ghermez yani chi? (a: harekat  b: tavaghof  c: sorat  d: gardesh)",
    "2. Dar meydan haegh ba ki ast? (a: samte rast  b: samte chap  c: dakhel meydan  d: hichkas)",
    "3. Dar bozorgrah dor zadan chetor ast? (a: azad  b: mamnoo  c: ba cheragh  d: shabane)",
    "4. Estefade az kamarband emni baraye ki ast? (a: ranande  b: jolo  c: hame sarneshinan  d: faghat bozorgrah)",
    "5. Dar mahale madrese sorat chetor bashad? (a: tond  b: motavaset  c: kam  d: mohem nist)",
    "6. Tabloye mosalas shekl baraye chist? (a: dastoor  b: khatar  c: etelaat  d: parking)",
    "7. Fasele ba mashine joloei dar baran bayad chishod? (a: kamtar  b: bishtar  c: sabet  d: sefr)",
    "8. Sabghat gereftan az rast dar che halati dorost ast? (a: hamishe  b: hargez  c: vaghti joloei be chap mipichad  d: dar shahr)",
    "9. Cheraghe zard yani chi? (a: amade tavaghof  b: oboor  c: bokh  d: park)",
    "10. Dar taqatoe bedoon cheragh haq taghadom ba ki ast? (a: chap  b: rast  c: poshti  d: bozorgtar)",
]

javabha = ["b", "c", "b", "c", "c", "b", "b", "c", "a", "b"]

nomre = 0

while True:
    menu = input("1.shoroo azmoon 2.natije 3.exit:")

    match menu:
        case "1":
            nomre = shoroo_azmoon(soalha, javabha)
        case "2":
            namayesh_natije(nomre)
        case "3":
            break