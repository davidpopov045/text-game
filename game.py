def main(state):    
    abandon = False

    while not state['flags']['game_over'] and not abandon:
        print_state(state)
        command = input("? ")        
        if command == 'выход':
            abandon = True
        else:
            do_command(state, command)        

    if abandon:
        print('ты не прошел уровень, до свидания')

def print_state(state):
    current = state['current']
    print()
    print(f"вы в {current['name']}")
    if state['items']:
        print('предметы: ' +
              ' '.join(state['items']))
    print('действия: ', end='')
    print(" ".join(current['commands'] + ['выход']))


def do_command(state, command):
    current = state['current']

    if command in current['commands']:
        if command == 'идти':
            command_go(state)
        elif command == 'смотреть':
            command_look(state)
        elif command == 'говорить':
            command_talk(state)
        elif command == 'открыть':
            command_open(state)
        elif command == 'съесть':
            command_eat(state)

    else:
        print('неправильное действие')


def command_go(state):
    current = state['current']
    
    locs = {loc['name']: loc 
            for loc in current['locations']}
    print('локации:')
    for loc in locs:
        print('\t' + loc)
    
    dest = input('куда идти? ')
    if dest in locs:
        state['current'] = locs[dest]
    else:
        print('нет такой локации')

def command_look(state):
    current = state['current']
    print(current['description'], end='')
def command_talk(state):
    current = state['current']   
    if current['name'] == 'кухня':
        if state['flags']['passed_exam']:
            print('здесь никого нет')
            return

        print('вы говорите с преподавателем')
        test = [('2 * 2 = ?', '4'),
                ('столица Бразилии', 'Бразилиа'),
                ('фамилия Наны из BLAST', 'Осаки')]
        good = True
        for q, correct in test:
            ans = input(q + ' ')
            if ans != correct:
                print('ПЛОХО! учитесь лучше!')
                good = False
                break
        if good:
            print('вы прекрасно образованы, мне больше нечего здесь делать!')
            print('моё почтение!')
            print()
            print('преподаватель уходит')
            state['flags']['passed_exam'] = True



def command_open(state):
    current = state['current']   
    if current['name'] == 'прихожая':
        print("что открыть:")
        print("дверь шкаф")
        obj = input("? ")
        if obj == 'дверь':
            if not state['flags']['passed_exam']:
                print('учитель не разрешает')
            elif not state['flags']['ate_puree']:
                print('мало сил.. что-нибудь бы съесть')
            else:
                print("ура! дверь открылась! ты вышел из квартиры!")
                state['flags']['game_over'] = True
        elif obj == 'шкаф':
            if state['flags']['took_spoon']:
                print('в шкафу ничего нет')
            else:
                state['flags']['took_spoon'] = True
                state['items'].append('ложка')
                print('в шкафу валяется старая ложка для обуви, ты взял её')
        else:
            print("нет такого предмета")
    elif current['name'] == 'кухня':
        print("что открыть:")
        print("холодильник")
        obj = input("? ")
        if obj == 'холодильник':
            print('в холодильнике ничего нет')                    
        else:
            print("нет такого предмета")


def command_eat(state):
    current = state['current']   
    if current['name'] == 'комната':
        if state['flags']['ate_puree']:
            print('тарелка пустая, ты уже всё съел!')
        else:
            if state['flags']['took_spoon']:
                print('ням-ням-ням')
                state['flags']['ate_puree'] = True
                state['items'].remove('ложка')
            else:
                print('руками есть пюре? надо поискать приборы!')



# kitchen - entrance - room

# locations

kitchen = {
    'name': 'кухня',
    'commands': ['идти', 'смотреть', 'говорить', 'открыть'],
    'description': """
Ты на светлой солнечной кухне.
В углу стоит холодильник,
за столом сидит преподаватель.
Открыта дверь в прихожую
""",
    'objects': ['преподаватель', 'холодильник']
}

room = {
    'name': 'комната',
    'commands': ['идти', 'смотреть', 'съесть'],
    'description': """
Ты в комнате с зелёными стенами.
У стены мягкая кровать,
на столе стоит тарелка пюре.
Открыта дверь в прихожую
""",
    'objects': ['пюре']
}

entrance = {
    'name': 'прихожая',
    'commands': ['идти', 'смотреть', 'открыть'],
    'description': """
Ты в прихожей, стоишь на коврике,
входная дверь вроде не заперта,
в углу стоит шкаф с одеждой.
Из прихожей можно пройти в кухню и в комнату.
""",
    'objects': ['шкаф', 'дверь']
}

kitchen['locations'] = [entrance]
room['locations'] = [entrance]
entrance['locations'] = [kitchen, room]

locations = [kitchen, 
             room,
             entrance]

flags = {
    'passed_exam': False,
    'ate_puree': False,
    'took_spoon': False,
    'game_over': False,    
}

state = {
    'current': entrance,
    'locations': locations,
    'items': [],
    'flags': flags    
}

main(state)