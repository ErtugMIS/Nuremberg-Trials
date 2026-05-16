import random
r = random.randint(1, 6)
chamber_list=[] #We have to define the list outside of the loop. Otherwise it will only save the last element.
alives=[]
died=""
for i in range(6):
    choosen = input("Type prisoner name")
    print("{} go to gas chamber".format(choosen))
    chamber_list.append(choosen)
print(
    chamber_list
)

#Roulette
gun_fired = False
print("SS officer take gun for russian roulette...")
cycle=1
while gun_fired == True:
    if cycle == r:
        print("bam! {} man died".format([cycle-1]))
        died = chamber_list[cycle-1]
        gun_fired == 1 #or we can say True
    else:
        print("tık. {} man alive next {} man.".format([cycle-1],[cycle]))
        alives.append(chamber_list[cycle - 1])
        cycle = cycle + 1



# rand ı yukarı yazmazsak her seferinde subay yeniden rastgele çevirecek.
#Ödev: Vurulduktan sonra listenin geri kalanı alive da gözükmek zorunda.