# Adivinhe o Número
 
>Jogo de adivinhar números no terminal com dois modos: você adivinha o número do computador, ou o computador adivinha o seu!
 
---
 
## Modos de jogo
 
### Modo Computador — *você adivinha*
O computador sorteia um número entre 1 e 50 e você tenta adivinhar. A cada tentativa, o jogo diz se seu chute foi alto demais ou baixo demais.
 
```
Adivinhe o número entre 1 e 50: 25
Que pena, foi muito baixo!
 
Adivinhe o número entre 1 e 50: 40
Que pena, foi muito alto!
 
Adivinhe o número entre 1 e 50: 35
Eba, você acertou o número 35 corretamente!!!
```
 
---
 
### Modo Usuário — *o computador adivinha*
Você pensa em um número entre 1 e 50 e o computador tenta adivinhar. Você guia o computador respondendo se o chute dele foi alto (A), baixo (B) ou correto (C).
 
```
25 é muito alto (A), muito baixo (B), ou está correto (C)? b
10 é muito alto (A), muito baixo (B), ou está correto (C)? a
8 é muito alto (A), muito baixo (B), ou está correto (C)? c
 
Ebaa, o computador acertou o número 8 corretamente!!
```
 
---
 
## Funcionalidades
 
- Número sorteado aleatoriamente a cada partida
- Dicas de "alto" e "baixo" a cada tentativa
- Jogo continua até o número ser acertado
- No modo usuário, o computador usa busca binária para adivinhar com eficiência

---
 
## Como usar
 
**Pré-requisito:** Python 3 instalado. 
</br> Verifique com:
```
python --version
```
 
1. Clone o repositório:
```
git clone https://github.com/ariannermc/Adivinhe-o-numero.git
cd Adivinhe-o-numero
```
 
2. Escolha o modo e execute:
```
# Modo: você adivinha o número do computador
python "adivinhe o numero (computador).py"
 
# Modo: o computador adivinha o seu número
python "adivinhe o numero (usuario).py"
```
 
---
 
## Estrutura do projeto
 
```
Adivinhe-o-numero/
├── adivinhe o numero (computador).py  # Você tenta adivinhar o número sorteado
└── adivinhe o numero (usuario).py     # O computador tenta adivinhar o seu número
```
 
---
 
## Tecnologias utilizadas
 
| Tecnologia | Uso |
|---|---|
| Python 3 | Linguagem principal |
| `random` | Sorteio do número aleatório |
 
> Nenhuma biblioteca externa é necessaria, usa somente recursos nativos no Python
 
---
 
## Autora
 
Feito por [**ariannermc**](https://github.com/ariannermc)
 
---
