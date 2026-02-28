power = int(input("Qual o Power do seu ataque?"))

stab = input("Tem stab? (sim/não)").strip().lower()

if stab == "sim":
    dano = power + 1
else:
    dano = power 

print(f"Seu dano é de {dano} pontos.")
