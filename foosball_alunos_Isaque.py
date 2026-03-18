import turtle as t
import functools
import random
import math
import csv
import os

LARGURA_JANELA = 1024
ALTURA_JANELA = 600
DEFAULT_TURTLE_SIZE = 40
DEFAULT_TURTLE_SCALE = 3
RAIO_JOGADOR = DEFAULT_TURTLE_SIZE / DEFAULT_TURTLE_SCALE
RAIO_BOLA = DEFAULT_TURTLE_SIZE / 2
PIXEIS_MOVIMENTO = 90
LADO_MAIOR_AREA = ALTURA_JANELA / 3
LADO_MENOR_AREA = 50
RAIO_MEIO_CAMPO = LADO_MAIOR_AREA / 2
START_POS_BALIZAS = ALTURA_JANELA / 4
BOLA_START_POS = (5,5)


# Funções responsáveis pelo movimento dos jogadores no ambiente. 
# O número de unidades que o jogador se pode movimentar é definida pela constante 
# PIXEIS_MOVIMENTO. As funções recebem um dicionário que contém o estado 
# do jogo e o jogador que se está a movimentar. 

def jogador_cima(estado_jogo, jogador):
    estado_jogo[jogador].sety(estado_jogo[jogador].ycor() + PIXEIS_MOVIMENTO)
    if estado_jogo[jogador].ycor() > 300:
        estado_jogo[jogador].sety(268)
        

def jogador_baixo(estado_jogo, jogador):
    estado_jogo[jogador].sety(estado_jogo[jogador].ycor() - PIXEIS_MOVIMENTO) 
    if estado_jogo[jogador].ycor() < -300:
        estado_jogo[jogador].sety(-261)
        
        
def jogador_direita(estado_jogo, jogador):
    estado_jogo[jogador].setx(estado_jogo[jogador].xcor() + PIXEIS_MOVIMENTO) 
    if estado_jogo[jogador].xcor() > 512:
        estado_jogo[jogador].setx(473)
        

def jogador_esquerda(estado_jogo, jogador):
    estado_jogo[jogador].setx(estado_jogo[jogador].xcor() - PIXEIS_MOVIMENTO) 
    if estado_jogo[jogador].xcor() < -512:
        estado_jogo[jogador].setx(-480)
        
        
def desenha_linhas_campo():
    field=t.Turtle()
    field.pen(pensize=12, pencolor="white")
    
    
    field.penup()
    field.goto(0,-ALTURA_JANELA/2)
    field.pendown()
    field.setheading(90)
    field.forward(ALTURA_JANELA)
    field.penup()
    field.goto(0,0-RAIO_MEIO_CAMPO) 
    field.setheading(0)
    field.pendown()
    field.circle(RAIO_MEIO_CAMPO)
    
    
    field.penup()
    field.goto(-LARGURA_JANELA/2,0+LADO_MAIOR_AREA/2) 
    field.setheading(0)
    field.pendown()
    field.forward(LADO_MENOR_AREA)
    field.right(90)
    field.forward(LADO_MAIOR_AREA)
    field.right(90)
    field.forward(LADO_MENOR_AREA)
    field.penup()
    field.goto(LARGURA_JANELA/2,0+LADO_MAIOR_AREA/2) 
    field.setheading(180)
    field.pendown()
    field.forward(LADO_MENOR_AREA)
    field.left(90)
    field.forward(LADO_MAIOR_AREA)
    field.left(90)
    field.forward(LADO_MENOR_AREA)    
    field.hideturtle()
    
    
    
    



def criar_bola():
    
    bola = t.Turtle()
    bola.up()
    bola.shape('circle')
    bola.shapesize(1)
    bola.color('black')
    dx = random.choice((-1, 1))
    dy = random.choice((-1, 1))

    bola.setposition(BOLA_START_POS)  # Set the initial position
    return {'objecto': bola, 'xx': dx, 'yy': dy, 'posicao_anterior': None}


    

def cria_jogador(x_pos_inicial, y_pos_inicial, cor):
    jogador = t.Turtle()# Create a Turtle object for the player
    jogador.shape("circle")  # Set the shape of the player to a circle
    jogador.shapesize(stretch_wid=DEFAULT_TURTLE_SCALE, stretch_len=DEFAULT_TURTLE_SCALE)  # Set the size of the player
    jogador.color(cor)  # Set the color of the player
    jogador.penup()
    jogador.goto(x_pos_inicial, y_pos_inicial)
    
    return jogador


def init_state():
    estado_jogo = {}
    estado_jogo['bola'] = None
    estado_jogo['jogador_vermelho'] = None
    estado_jogo['jogador_azul'] = None
    estado_jogo['var'] = {
        'bola' : [],
        'jogador_vermelho' : [],
        'jogador_azul' : [],
    }
    estado_jogo['pontuacao_jogador_vermelho'] = 0
    estado_jogo['pontuacao_jogador_azul'] = 0
    return estado_jogo

def cria_janela():
    #create a window and declare a variable called window and call the screen()
    window=t.Screen()
    window.title("Foosball Game")
    window.bgcolor("green")
    window.setup(width = LARGURA_JANELA,height = ALTURA_JANELA)
    window.tracer(0)
    return window

def cria_quadro_resultados():
    #Code for creating pen for scorecard update
    quadro=t.Turtle()
    quadro.speed(0)
    quadro.color("Blue")
    quadro.penup()
    quadro.hideturtle()
    quadro.goto(0,260)
    quadro.write("Internacional: 0\t\tGrêmio FBPA: 0 ", align="center", font=('Monaco',24,"normal"))
    return quadro


def terminar_jogo(estado_jogo):
    print("Adeus")
    estado_jogo['janela'].bye()

    # atualizar número de partidas
    total_matches_played = 0
    if os.path.exists('historico_resultados.csv'):
        with open('historico_resultados.csv', 'r', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                total_matches_played += 1

    # Pegar o resultado final
    resultado_final = f"Internacional: {estado_jogo['pontuacao_jogador_vermelho']}\tGrêmio FBPA: {estado_jogo['pontuacao_jogador_azul']}"

    # escrever o resultado no ficheiro
    with open('historico_resultados.csv', 'a', newline='') as csvfile:
        fieldnames = ['NJogo', 'JogadorVermelho', 'JogadorAzul']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        if total_matches_played == 0:
            writer.writeheader()
        
        writer.writerow({
            'NJogo': total_matches_played + 1,
            'JogadorVermelho': estado_jogo['pontuacao_jogador_vermelho'],
            'JogadorAzul': estado_jogo['pontuacao_jogador_azul']
        })
def setup(estado_jogo, jogar):
    janela = cria_janela()
    #Assign keys to playA
    janela.listen()
    if jogar:
        janela.onkeypress(functools.partial(jogador_cima, estado_jogo, 'jogador_vermelho') ,'w')
        janela.onkeypress(functools.partial(jogador_baixo, estado_jogo, 'jogador_vermelho') ,'s')
        janela.onkeypress(functools.partial(jogador_esquerda, estado_jogo, 'jogador_vermelho') ,'a')
        janela.onkeypress(functools.partial(jogador_direita, estado_jogo, 'jogador_vermelho') ,'d')
        janela.onkeypress(functools.partial(jogador_cima, estado_jogo, 'jogador_azul') ,'Up')
        janela.onkeypress(functools.partial(jogador_baixo, estado_jogo, 'jogador_azul') ,'Down')
        janela.onkeypress(functools.partial(jogador_esquerda, estado_jogo, 'jogador_azul') ,'Left')
        janela.onkeypress(functools.partial(jogador_direita, estado_jogo, 'jogador_azul') ,'Right')
        janela.onkeypress(functools.partial(terminar_jogo, estado_jogo) ,'Escape')
        quadro = cria_quadro_resultados()
        estado_jogo['quadro'] = quadro
    desenha_linhas_campo()
    bola = criar_bola()
    jogador_vermelho = cria_jogador(-((ALTURA_JANELA / 2) + LADO_MENOR_AREA), 0, "red")
    jogador_azul = cria_jogador(((ALTURA_JANELA / 2) + LADO_MENOR_AREA), 0, "blue")
    estado_jogo['janela'] = janela
    estado_jogo['bola'] = bola
    estado_jogo['jogador_vermelho'] = jogador_vermelho
    estado_jogo['jogador_azul'] = jogador_azul


def update_board(estado_jogo):
    estado_jogo['quadro'].clear()
    estado_jogo['quadro'].write("Internacional: {}\t\tGrêmio FBPA: {} ".format(estado_jogo['pontuacao_jogador_vermelho'], estado_jogo['pontuacao_jogador_azul']),align="center",font=('Monaco',24,"normal"))

def movimenta_bola(estado_jogo):
    b= estado_jogo['bola']
    bola = b['objecto']  
    x = b['xx']
    y = b['yy']
    b['posicao_anterior'] = bola.position()
    bola.setheading(bola.towards(b['xx'],b['yy']))

    bola.goto(((bola.xcor() + x/2)), (((bola.ycor() + y/2))))
    
    return estado_jogo    
   
'''
    Função responsável pelo movimento da bola que deverá ser feito tendo em conta a
    posição atual da bola e a direção em xx e yy.
    '''


def verifica_colisoes_ambiente(estado_jogo):
    # colisão da bola com o ambiente
    b= estado_jogo['bola']
    bola = b['objecto']  
    x = b['xx']
    y = b['yy']
    b['posicao_anterior'] = bola.position()
    
    if abs(round(bola.ycor())) >= (ALTURA_JANELA / 2 - RAIO_BOLA):
        b['yy'] = -b['yy']
    if abs(round(bola.xcor())) >= (LARGURA_JANELA / 2 - RAIO_BOLA):
        b['xx'] = -b['xx']
    return estado_jogo
'''
    Função responsável por verificar se há colisões com os limites do ambiente, 
    atualizando a direção da bola. Não se esqueça de considerar que nas laterais, 
    fora da zona das balizas, a bola deverá inverter a direção onde atingiu o limite.
    '''


def verifica_golo_jogador_vermelho(estado_jogo):
    bola_x = estado_jogo['bola']['objecto'].xcor()
    bola_y = estado_jogo['bola']['objecto'].ycor()
    jogar = 'jogar'
    if (bola_x > 512 - RAIO_BOLA*1.2) and ((LADO_MAIOR_AREA/2 - RAIO_BOLA)*-1 < bola_y < (LADO_MAIOR_AREA/2 - RAIO_BOLA)):
        estado_jogo['pontuacao_jogador_vermelho'] += 1
        # Chama a função para salvar as informações para o VAR
        guarda_posicoes_para_var(estado_jogo)        
        # Reinicia o jogo com a bola ao centro
        estado_jogo['janela'].clear()
        setup(estado_jogo, jogar)        
        update_board(estado_jogo)
    return estado_jogo
        

'''
    Função responsável por verificar se um determinado jogador marcou golo. 
    Para fazer esta verificação poderá fazer uso das constantes: 
    LADO_MAIOR_AREA e 
    START_POS_BALIZAS. 
    Note que sempre que há um golo, deverá atualizar a pontuação do jogador, 
    criar um ficheiro que permita fazer a análise da jogada pelo VAR, 
    e reiniciar o jogo com a bola ao centro. 
    O ficheiro para o VAR deverá conter todas as informações necessárias 
    para repetir a jogada, usando as informações disponíveis no objeto 
    estado_jogo['var']. O ficheiro deverá ter o nome 
    
    replay_golo_jv_[TotalGolosJogadorVermelho]_ja_[TotalGolosJogadorAzul].txt 
    
    onde [TotalGolosJogadorVermelho], [TotalGolosJogadorAzul] 
    deverão ser substituídos pelo número de golos marcados pelo jogador vermelho 
    e azul, respectivamente. Este ficheiro deverá conter 3 linhas, estruturadas 
    da seguinte forma:
    Linha 1 - coordenadas da bola;
    Linha 2 - coordenadas do jogador vermelho;
    Linha 3 - coordenadas do jogador azul;
    
    Em cada linha, os valores de xx e yy das coordenadas são separados por uma 
    ',', e cada coordenada é separada por um ';'.
    '''

def verifica_golo_jogador_azul(estado_jogo):
    bola_x = estado_jogo['bola']['objecto'].xcor()
    bola_y = estado_jogo['bola']['objecto'].ycor()
    jogar = 'jogar'
    if (bola_x < -512 + RAIO_BOLA*1.2) and ((LADO_MAIOR_AREA/2 - RAIO_BOLA)*-1 < bola_y < (LADO_MAIOR_AREA/2 - RAIO_BOLA)):
        estado_jogo['pontuacao_jogador_azul'] += 1
        # Chama a função para salvar as informações para o VAR
        guarda_posicoes_para_var(estado_jogo)        
        # Reinicia o jogo com a bola ao centro
        estado_jogo['janela'].clear()
        setup(estado_jogo, jogar)        
        update_board(estado_jogo)
    return estado_jogo
'''
    Função responsável por verificar se um determinado jogador marcou golo. 
    Para fazer esta verificação poderá fazer uso das constantes: 
    LADO_MAIOR_AREA e 
    START_POS_BALIZAS. 
    Note que sempre que há um golo, deverá atualizar a pontuação do jogador, 
    criar um ficheiro que permita fazer a análise da jogada pelo VAR, 
    e reiniciar o jogo com a bola ao centro. 
    O ficheiro para o VAR deverá conter todas as informações necessárias 
    para repetir a jogada, usando as informações disponíveis no objeto 
    estado_jogo['var']. O ficheiro deverá ter o nome 
    
    replay_golo_jv_[TotalGolosJogadorVermelho]_ja_[TotalGolosJogadorAzul].txt 
    
    onde [TotalGolosJogadorVermelho], [TotalGolosJogadorAzul] 
    deverão ser substituídos pelo número de golos marcados pelo jogador vermelho 
    e azul, respectivamente. Este ficheiro deverá conter 3 linhas, estruturadas 
    da seguinte forma:
    Linha 1 - coordenadas da bola;
    Linha 2 - coordenadas do jogador vermelho;
    Linha 3 - coordenadas do jogador azul;
    
    Em cada linha, os valores de xx e yy das coordenadas são separados por uma 
    ',', e cada coordenada é separada por um ';'.
    '''


def verifica_golos(estado_jogo):
    verifica_golo_jogador_vermelho(estado_jogo)
    verifica_golo_jogador_azul(estado_jogo)


def verifica_toque_jogador_azul(estado_jogo): 
    bola = estado_jogo['bola']['objecto']  # Correct key is 'turtle' instead of 'objecto'
    x = estado_jogo['bola']['xx']
    y = estado_jogo['bola']['yy']
    estado_jogo['bola']['posicao_anterior'] = bola.position()    
    jogador = estado_jogo['jogador_azul']

    # Verifica a distância entre os centros da bola e do jogador
    distância_centros = math.sqrt((bola.xcor() - jogador.xcor())**2 + (bola.ycor() - jogador.ycor())**2)
    norma_vetores =(((bola.xcor()*jogador.xcor()) + (bola.ycor()*jogador.ycor()))/ math.sqrt((bola.xcor() - jogador.xcor())**2 + (bola.ycor() - jogador.ycor())**2))
    # Se houver colisão
    if distância_centros < RAIO_JOGADOR + RAIO_BOLA:
        normal_x = (bola.xcor() - jogador.xcor()) / distância_centros
        normal_y = (bola.ycor() - jogador.ycor()) / distância_centros

        # Calcula o vetor de reflexão
        vetor_refletido = (estado_jogo['bola']['xx']* normal_x + estado_jogo['bola']['yy']* normal_y) * 2.0
        estado_jogo['bola']['xx'] -= vetor_refletido * normal_x
        estado_jogo['bola']['yy'] -= vetor_refletido * normal_y

        # Move a bola para fora do jogador para evitar que fiquem colidindo constantemente
        novo_x = jogador.xcor() + (RAIO_JOGADOR + RAIO_BOLA + 1) * normal_x
        novo_y = jogador.ycor() + (RAIO_JOGADOR + RAIO_BOLA + 1) * normal_y
        bola.setpos(novo_x, novo_y)     
        
'''
    Função responsável por verificar se o jogador tocou na bola. 
    Sempre que um jogador toca na bola, deverá mudar a direção desta.
'''


def verifica_toque_jogador_vermelho(estado_jogo):
    bola = estado_jogo['bola']['objecto']  # Correct key is 'turtle' instead of 'objecto'
    x = estado_jogo['bola']['xx']
    y = estado_jogo['bola']['yy']
    estado_jogo['bola']['posicao_anterior'] = bola.position()    
    jogador = estado_jogo['jogador_vermelho']

    # Verifica a distância entre os centros da bola e do jogador
    distância_centros = math.sqrt((bola.xcor() - jogador.xcor())**2 + (bola.ycor() - jogador.ycor())**2)
    norma_vetores =(((bola.xcor()*jogador.xcor()) + (bola.ycor()*jogador.ycor()))/ math.sqrt((bola.xcor() - jogador.xcor())**2 + (bola.ycor() - jogador.ycor())**2))
    # Se houver colisão
    if distância_centros < RAIO_JOGADOR + RAIO_BOLA:
        normal_x = (bola.xcor() - jogador.xcor()) / distância_centros
        normal_y = (bola.ycor() - jogador.ycor()) / distância_centros

        # Calcula o vetor de reflexão
        vetor_refletido = (estado_jogo['bola']['xx']* normal_x + estado_jogo['bola']['yy']* normal_y) * 2.0
        estado_jogo['bola']['xx'] -= vetor_refletido * normal_x
        estado_jogo['bola']['yy'] -= vetor_refletido * normal_y

        # Move a bola para fora do jogador para evitar que fiquem colidindo constantemente
        novo_x = jogador.xcor() + (RAIO_JOGADOR + RAIO_BOLA + 1) * normal_x
        novo_y = jogador.ycor() + (RAIO_JOGADOR + RAIO_BOLA + 1) * normal_y
        
        bola.setpos(novo_x, novo_y)        
    '''
    Função responsável por verificar se o jogador tocou na bola. 
    Sempre que um jogador toca na bola, deverá mudar a direção desta.
    '''
  

def guarda_posicoes_para_var(estado_jogo):
    estado_jogo['var']['bola'].append(estado_jogo['bola']['objecto'].pos())
    estado_jogo['var']['jogador_vermelho'].append(estado_jogo['jogador_vermelho'].pos())
    estado_jogo['var']['jogador_azul'].append(estado_jogo['jogador_azul'].pos())


def main():
    estado_jogo = init_state()
    setup(estado_jogo, True)
    while True:
        estado_jogo['janela'].update()
        if estado_jogo['bola'] is not None:
            movimenta_bola(estado_jogo)
        verifica_colisoes_ambiente(estado_jogo)
        verifica_golos(estado_jogo)
        if estado_jogo['jogador_vermelho'] is not None:
            verifica_toque_jogador_azul(estado_jogo)
        if estado_jogo['jogador_azul'] is not None:
            verifica_toque_jogador_vermelho(estado_jogo)

if __name__ == '__main__':
    main()