tableau =[0,2,4,6,8,9,14,67]
def dichotomie(tab,x):
    gauche=0
    droite=len(tab)-1
    while gauche<=droite:
        millieu=(gauche + droite)//2
        if tab[millieu]==x:
            return millieu 
        elif tab[millieu]<x:
            gauche=millieu+1
        else:
            droite=millieu-1
    return -1
x=dichotomie(tableau,8)
print(x)

        
