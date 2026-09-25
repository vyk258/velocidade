v0 = 10.0   # Velocidade inicial
a = -9.8    # Aceleração (gravidade)

# 2. Executar a simulação no tempo
for i in range(21):
    t = i * 0.1
    v = v0 + a * t
    print(t, v)
    
    if v <= 0:
        print("Atingiu a altura máxima (velocidade zera/fica negativa).")
        break 


v0 = 25     # Velocidade inicial
a = -9.8    # Aceleração (gravidade)

# 2. Executar a simulação no tempo
for i in range(21):
    t = i * 0.1
    v = v0 + a * 5
    print(t, v)
    
    if v <= 0:
        print("Atingiu a altura máxima (velocidade zera/fica negativa).")
        break 
