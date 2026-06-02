vodka={"Magic Moments": 700,
    "White Mischief": 650,
    "Romanov": 600,
    "Smirnoff No. 21": 1200,
    "Absolut": 2200,
    "Grey Goose": 5500,
    "Belvedere": 5000,
    "Finlandia": 1800,
    "Skyy Vodka": 1700,
    "Eristoff": 1100,
    "Stolichnaya": 1900,
    "Ketel One": 3000,
    "Ciroc": 4500,
    "Smoke Lab": 1400,
    "42 Below": 2500}
whiskey={"Royal Stag": 650,
    "Imperial Blue": 600,
    "McDowell's No.1": 650,
    "Blenders Pride": 1100,
    "Antiquity Blue": 1300,
    "Signature": 1000,
    "100 Pipers": 1500,
    "Teacher's Highland Cream": 1800,
    "Black Dog Triple Gold Reserve": 2500,
    "Black & White": 1800,
    "VAT 69": 1700,
    "Ballantine's Finest": 2200,
    "Johnnie Walker Red Label": 2200,
    "Johnnie Walker Black Label": 4500,
    "Jameson": 2500,
    "Chivas Regal 12": 4200,
    "Glenlivet 12": 5500,
    "Glenfiddich 12": 6000,
    "Monkey Shoulder": 4200,
    "Amrut Fusion": 4500,
    "Paul John Brilliance": 3500,
    "Rampur Select": 6500,
    "Jack Daniel's Old No. 7": 3500,
    "Jim Beam White": 2200,
    "Maker's Mark": 4500}
rum = {
    "Old Monk": 700,
    "McDowell's Celebration Rum": 650,
    "Bacardi White": 1300,
    "Bacardi Black": 1400,
    "Captain Morgan": 1200,
    "Malibu": 1800,
    "Havana Club 3": 2200,
    "Captain Morgan Spiced Gold": 1400,
    "Old Port": 750,
    "Contessa Rum": 650
}

gin = {
    "Blue Riband Gin": 700,
    "Greater Than": 1400,
    "Hapusa": 2800,
    "Stranger & Sons": 2200,
    "Bombay Sapphire": 2600,
    "Tanqueray": 2800,
    "Gordon's": 1800,
    "Beefeater": 2400,
    "Roku": 3500,
    "The Botanist": 4500
}


tequila = {
    "Jose Cuervo Especial": 2500,
    "Olmeca Blanco": 2800,
    "Olmeca Gold": 3000,
    "Patron Silver": 7000,
    "Don Julio Blanco": 8500,
    "Sauza Silver": 2200,
    "1800 Reposado": 5500
}

brandy = {
    "McDowell's No.1 Brandy": 700,
    "Mansion House": 800,
    "Honey Bee": 750,
    "Old Admiral": 700,
    "Courrier Napoleon": 1200,
    "Morpheus": 1100,
    "Hennessy VS": 4500,
    "Remy Martin VSOP": 7000
}
cognac = {
    "Hennessy VS": 4500,
    "Hennessy VSOP": 8500,
    "Remy Martin VSOP": 7000,
    "Martell VS": 5000,
    "Martell VSOP": 9000,
    "Courvoisier VS": 5500
}

liqueur = {
    "Baileys Irish Cream": 2200,
    "Jagermeister": 2500,
    "Kahlua": 1800,
    "Cointreau": 2800,
    "Campari": 2500,
    "Malibu": 1800,
    "Sambuca": 2200
}
budget=int(input("Enter your budget: "))
taste=input("What do you like? \nVodka/Whiskey/Gin/Rum/Tequila/Brandy/Cognac/Liquer: ")


if(taste.lower()=="vodka"):
    print("You can have: \t")
    for name in vodka.keys():
        if vodka.get(name)<=budget:
            print(name.upper()," Rs.",vodka.get(name))
        else:
            print("nothing")
            break



if(taste.lower()=="whiskey"):
    print("You can have: \t")
    for name in whiskey.keys():
        if whiskey.get(name)<=budget:
            print(name.upper()," Rs.",whiskey.get(name))
        else:
            print("nothing")
            break




if(taste.lower()=="gin"):
    print("You can have: \t")
    for name in gin.keys():
        if gin.get(name)<=budget:
            print(name.upper()," Rs.",gin.get(name))
        else:
            print("nothing") 
            break




if(taste.lower()=="rum"):
    print("You can have: \t")
    for name in rum.keys():
        if rum.get(name)<=budget:
            print(name.upper()," Rs.",rum.get(name))
        else:
            print("nothing")
            break




if(taste.lower()=="tequila"):
    print("You can have: \t")
    for name in tequila.keys():
        if tequila.get(name)<=budget:
            print(name.upper()," Rs.",tequila.get(name))
        else:
            print("nothing")
            break



if(taste.lower()=="brandy"):
    print("You can have: \t")
    for name in brandy.keys():
        if brandy.get(name)<=budget:
            print(name.upper()," Rs.",brandy.get(name))
        else:
            print("nothing")
            break

        

if(taste.lower()=="cognac"):
    print("You can have: \t")
    for name in cognac.keys():
        if cognac.get(name)<=budget:
            print(name.upper()," Rs.",cognac.get(name))
        else:
            print("nothing")
            break

        

if(taste.lower()=="liqueur"):
    print("You can have: \t")
    for name in liqueur.keys():
        if liqueur.get(name)<=budget:
            j=name.upper()+" Rs."+liqueur.get(name)
            print(name.upper()," Rs.",liqueur.get(name))
        else:
            print("nothing")
            break

input("\nPress Enter to exit...")