def minion_game(s):
    vowels = set('AEIOU')
    n = len(s)
    kevin = 0
    stuart = 0
    
    for i, ch in enumerate(s):
        if ch in vowels:
            kevin += n - i
        else:
            stuart += n - i
    
    if kevin > stuart:
        print("Kevin", kevin)
    elif stuart > kevin:
        print("Stuart", stuart)
    else:
        print("Draw")

# Get input and run the game
s = input()
minion_game(s)