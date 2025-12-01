def save_inputs():
    number = int(input("Enter problem number: "))

    i = 1
    while True:
        data = input(f"input {i}: (q or ctrl + c to stop, empty to skip) ")
        if data.lower() == 'q':
            break
        if data == '':
            i += 1
            continue
        with open(f'in_{number}_{i}.txt', 'w') as f:
            f.write(data)
        i += 1


def load_input(problem_number, input_number):
    filename = f'in_{problem_number}_{input_number}.txt'
    with open(filename, 'r') as f:
        data = f.read()
    return data

def load_inputs(problem_number):
    data = []
    i = 1
    while True:
        try:
            data.append(load_input(problem_number, i))
        except FileNotFoundError:
            break
    return data
        
if __name__ == '__main__':
    save_inputs()
