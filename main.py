import pandas as pd
import pywhatkit as kit
import time

df_gastos = pd.read_csv('gastos.csv')   
df_contatos = pd.read_csv('contatos.csv', dtype={'numero': str})

df_devedores = df_gastos[df_gastos['pago'].str.lower() == 'não']

valores_devidos = df_devedores.groupby('nome')['valor'].sum().reset_index()

df_mensagem = pd.merge(valores_devidos, df_contatos, on='nome', how='left')

def enviar_mensagem(numero, mensagem, tempo_espera=20):

    if not str(numero).startswith('+'):
        numero = '+' + str(numero)

    agora = time.localtime()
    hora_envio = agora.tm_hour
    minuto_envio = agora.tm_min + 2
    if minuto_envio > 59:
        minuto_envio = 0
        hora_envio = (hora_envio + 1) % 24

    print(f"Enviando para {numero}: {mensagem}")
    kit.sendwhatmsg_instantly(numero, mensagem, tab_close=True, close_time=3)

soma = 0

for index, row in df_mensagem.iterrows():
    nome = row['nome']
    valor = row['valor']
    numero = row['numero']
    soma += valor

    if pd.isna(numero):
        print(f"Número não encontrado para {nome}. Pulando...")
        continue

    mensagem = f"""
    Bom dia,  ✨🎄
Segue abaixo o resumo dos débitos referentes às Trufas Gato 🐱🐾, conforme as anotações do período de 05/11 a 29/11.

Fico no aguardo do comprovante por aqui mesmo, por gentileza.  
Muito obrigada! Nos falamos novamente ano que vem🎅🎁

Valor total: R$  {valor:.2f}
Chave Pix: beatricyazevedo1@gmail.com

Desejo um mês cheio de luz, alegrias e boas energias natalinas! 🎄✨
    """
    print(mensagem)
    enviar_mensagem(numero, mensagem)

    time.sleep(60)

print(f"Total geral devido: R$ {soma:.2f}")