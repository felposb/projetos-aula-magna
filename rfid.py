from datetime import datetime
import json
import serial
ALUNOS = 'dados/alunos.json'
CHAMADA = 'dados/chamada.json'
def proximo_id(lista):
    if not lista:
        return 1
    return max(item.get('id') for item in lista) + 1

def carregar(arquivo):
    with open(arquivo, 'r', encoding='utf-8') as f:
        return json.load(f)

def salvar(arquivo, dados):
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)
        
def horario():
    return datetime.now().strftime("%d/%m/%y %H:%M:%S") 

def buscar_aluno_por_uid(uid):
    alunos = carregar(ALUNOS)
    for aluno in alunos:
        mesmo_uid = aluno.get('uid') == uid
        if mesmo_uid:
            return aluno
    return None
def criarAluno(uid):
    alunos = carregar(ALUNOS)
    
    for aluno in alunos:
        mesmo_uid = aluno.get('uid') == uid
        if mesmo_uid:
            return 'Aluno ja cadastrado'
    nome = input('Informe o nome: ') 
    resposta = {
        'id': proximo_id(alunos),
        'uid': uid,
        'nome': nome,
    }
    alunos.append(resposta)
    salvar(ALUNOS, alunos)
    return 'Criado com sucesso'

def registrarChamada(uid):
    chamada = carregar(CHAMADA)
    aluno_encontrado = buscar_aluno_por_uid(uid)
    
    if aluno_encontrado is None:
        return 'Aluno não cadastrado'
    for aluno in chamada:
        ja_esta = aluno.get('uid') == uid
        if ja_esta:
            return 'Ja esta na chamada'
    resposta = {
        'id': proximo_id(chamada),
        'uid': uid,
        'nome': aluno_encontrado.get('nome'),
        'horario': horario()
    }
    chamada.append(resposta)
    salvar(CHAMADA, chamada)
    return 'Registrado na chamada'
PORT = 'COM3'
BAUD = 9600

arduino = serial.Serial(PORT, BAUD)
print('lendo...')
while True:
    uid = arduino.readline().decode().strip()
    if uid:
        print(uid)
        aluno = buscar_aluno_por_uid(uid)
        if aluno is None:
            resposta = criarAluno(uid)
            print(resposta)
        else:
            resposta = registrarChamada(uid)
            print(resposta)
            
        