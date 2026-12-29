from enum import Enum

class rarity(str, Enum): # TODO: I didn't put too much effort in understanding this, double check
    """
    Rarity of a Card
    """
    SIR = "Special Illustration Rare"
    IR = "Illustration Rare"
    MHR = "Mega Hyper Rare"
    H = "Holofoil Rare"
    S = "Shiny Rare"
    DR = "Double Rare"
    UR = "Ultra Rare"
    SR = "Secret Rare"
    HR = "Hyper Rare"
    C = "Common"
    U = "Uncommon"
    R = "Rare"
    P = "Promo"