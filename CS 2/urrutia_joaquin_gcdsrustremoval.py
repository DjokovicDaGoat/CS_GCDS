import time
'''
┌───────────────────────────────────────────────────────────────────────────┐
│                             GCDS RUST REMOVAL                             │
├───────────────────────────────────────────────────────────────────────────|                               
│Sources: https://tinyurl.com/473r8csp                                      |    
|Name: Joaquin Urrutia                                                      |
|Description: Classifies the type of package and total price given          |
|package measurments and shipping zone                                      |
|Bugs: None known                                                           |
|Date: 12/15/2026                                                           |
|Bonuses:                                                                   |
|Log: Initial version: 12/12/2026                                           |                                                        
│                                                                           |
└───────────────────────────────────────────────────────────────────────────┘

4,4,.009, 02893, 08516
5, 7,.013, 07245, 45216
5, 7,.2, 45216, 89175
10, 12, .4, 15623, 89175
'''


def get_type(length, height, width):
    '''
    Description
        Identifies the type of the package using the given measurments of the package
    Args:
        length(float)
        height(float)
        width(float)
    Returns:
        types(str)
    '''
    #Start with an empty string before checking package size rules
    types = ""

    if length >= 3.5 and length <= 4.25 and height >= 3.5 and height <= 6 and width >= 0.007 and width <= 0.016:
        types = "post card"
    elif length >= 4.25 and length <= 6 and height >= 5 and height <= 11.5 and width >= 0.007 and width <= 0.015:
        types = "large post card"
    elif length >= 3.5 and length <= 6.125 and height >= 5 and height <= 11.5 and width >= 0.016 and width <= 0.25:
        types = "envelope"
    elif length >= 6.125 and length <= 24 and height >= 5 and height <= 15 and width >= 0.016 and width <= 0.5:
        types = "large envelope"
    elif length + 2 * width + 2 * height < 84:
        types = "package"
    elif length + 2 * width + 2 * height < 130:
        types = "large package"
    else:
        types = "unmailable"

    return types

    



def get_zones(zips):
    '''
    Description
        Identifies the type of zone the package is coming from and ending
    Args:
        zips(int)
        
    Returns:
        zones(int)
    '''
    #Match the ZIP code to a shipping zone from 1 to 6
    if zips >= 1 and zips  <= 6999:
        zones = 1
    elif zips >= 7000 and zips <= 19999:
        zones = 2
    elif zips >= 20000 and zips <= 35999:
        zones = 3
    elif zips >= 36000 and zips <= 62999:
        zones = 4
    elif zips >= 63000 and zips <= 84999:
        zones = 5
    elif zips >= 85000 and zips <= 99999:
        zones = 6
    else:
        return None

    return zones




    
def get_price(types, distance):
    '''
    Description
        Depending on the type of package, the function will identify the total price. 
        By getting distance from inside the main function, and bring the package type, depedning on the senariom the costs will be different.
        A post card only requires $.2 dollars and each zone travled is 0.3, while a normal package is $2.95 and $.25 per zone travled.
    Args:
        types(str)
        Distance(int)
        
    Returns:
        price(float)
    '''
#Caluculates the total cost using base cost and total distance travled

    if types == "post card":
        price = 0.20 + 0.03 * distance
    elif types == "large post card":
        price = 0.37 + 0.03 * distance
    elif types == "envelope":
        price = 0.37 + 0.04 * distance
    elif types == "large envelope":
        price = 0.60 + 0.05 * distance
    elif types == "package":
        price = 2.95 + 0.25 * distance
    elif types == "large package":
        price = 3.95 + 0.35 * distance
    else:
        return "Unmailable"

    
    return f"{price:.2f}"                            #makes sure that if price has sevarl values after decimal place, that it rounds to the nearest hundreth

def main():
    '''
    Description:
        entry point
    
    Args:
        none
    
    Returns:
        nonething
    '''
    #Runs through 5 different data sets untill program ends.
    counter = 0                         
    while counter < 5:
        data = input("Please input the given information: ").split(",")
       
        length = float(data[0])                                              #defines length as the first value of data given 
        height = float(data[1])                                              #defines height as the second value of data given 
        width = float(data[2])                                               #defines width as the third value of data given 
        start_zip = int(data[3])                                             #defines start_zip as the fourth value of data given 
        end_zip = int(data[4])                                               #defines end_zip as the fifth value of data given 

        types = get_type(length, height, width)                              #sets types as the place holder for what is retunred in get_type(length, height, width)
                                                           

        distance = abs(get_zones(start_zip)- get_zones(end_zip))             #gets the absute value of the zones. In order for the claculation of have occured, the function needs to be called twice with the start zip being an argument and the end zip. The absolutlte value is the distance of the two zones.

        price = get_price(types, distance)
        print(price.lstrip("0"))                                              #if the price is less then 1, the 0 b the before deicimal will be removed. Overall price remains the same.

    
main()