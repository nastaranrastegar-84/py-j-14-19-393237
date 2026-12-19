


from sabt_file import sabt_bargh
from mohasebe_file import mohasebe_hazine
from vaziat_file import vaziat_bargh

masraf = []
hazine = 0

while True:
    menu = input("1.sabt bargh 2.mohasebe hazine 3.vaziat bargh 4.exit:")

    match menu:
        case "1":
            sabt_bargh(masraf)
        case "2":
            hazine = mohasebe_hazine(masraf)
        case "3":
            vaziat_bargh(masraf)
        case "4":
            break