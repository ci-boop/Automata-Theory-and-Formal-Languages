#Automata Theory and Formal Languages
#Cloyd Ian L. Villanueva
#Laboratory 1

#1. Provide three(3) examples of accepted and three(3) rejected

binary_transitions = {
    'a': {'0': 'a', '1': 'b'},
    'b': {'0': '1', '1': 'a'},
    '1': {'0': '1', '1': '1'}
}
binary_start = 'a'
binary_final = {'1'}

def run_binary(string):
    state = binary_start
    for ch in string:
        if ch not in binary_transitions[state]:
            return False
        state = binary_transitions[state][ch]
    return state in binary_final

# Number 1 Result
test_strings = ["10", "100", "101", "0", "11", "01"]
print("DFA 1 Results:")
for s in test_strings:
    print(f"{s} -> {'Accepted' if run_binary(s) else 'Rejected'}")
    
    
#2. Provide three(3) examples of accepted and three(3) rejected.

binary2_transitions = {
    'q0': {'a': 'q1', 'b': 'q2'},
    'q1': {'a': 'q3', 'b': 'q0'},
    'q2': {'a': 'q0', 'b': 'q3'},
    'q3': {'a': 'q2', 'b': 'q1'}
}
binary2_start = 'q0'
binary2_final = {'q0', 'q3'}  

def run_binary2(string):
    state = binary2_start
    for ch in string:
        if ch not in binary2_transitions[state]:
            return False
        state = binary2_transitions[state][ch]
    return state in binary2_final

# Number 2 Result
test_strings = ["ab", "ba", "aabb", "a", "b", "aaa"]
print("\nDFA 2 Results:")
for s in test_strings:
    print(f"{s} -> {'Accepted' if run_binary2(s) else 'Rejected'}") 