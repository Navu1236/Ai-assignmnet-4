import itertools

def solve_cryptarithmetic():
    print("Solving TWO + TWO = FOUR...\n")
    
    letters = 'TWOFUR'
    
    digits = range(10)
    for perm in itertools.permutations(digits, len(letters)):
        assignment = dict(zip(letters, perm))
        
        if assignment['T'] == 0 or assignment['F'] == 0:
            continue
        two = assignment['T'] * 100 + assignment['W'] * 10 + assignment['O']
        four = assignment['F'] * 1000 + assignment['O'] * 100 + assignment['U'] * 10 + assignment['R']
        
        if two + two == four:
            print("Solution Found!")
            print("-" * 15)
            print(f"   TWO   ({two})")
            print(f"+  TWO   ({two})")
            print("-" * 15)
            print(f"= FOUR  ({four})\n")
            
            print("Letter Mapping:")
            for letter, digit in assignment.items():
                print(f"  {letter}: {digit}")
            return 

solve_cryptarithmetic()