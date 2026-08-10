import random
locais = ("praia","floresta","montanha","caverna","lago")
itens_diponiveis = {
    "fruta":{"energia":10,"perigo":False},
    "peixe":{"energia":15,"perigo":False},
    "agua estranha":{"energia":-10,"perigo":True},
    "madeira":{"energia":5,"perigo":False},
    "cogumelo misterioso":{"energia":-15,"perigo":True},
    "pedra":{"energia":0,"perigo":False},
}
inventario = []
perigos = set()
energia = 20
meta = 50
print("🏝️ Bem-vindo à Ilha Tech!")
print("Seu objetivo é juntar 50 pontos de energia para escapar da ilha.")
print("Boa sorte!\n")
while energia<meta:
    print(f"\n⚡ Energia atual: {energia}")
    print("📍 Locais disponíveis para explorar:")
    for i,local in enumerate(locais):
        print(f"{i+1}. {local}")
    escolha = int(input("Escolha um local para explorar (1-5): "))
    local_escolhido = locais [escolha-1]
    print(f"\n➡️ Você explorou a {local_escolhido}...")
    if random.random()<0.7:
        item = random.choice(list(itens_diponiveis.keys()))
        inventario.append(item)
        print(f"🎒 Você encontrou um item: {item}")
        usar=input("Deseja usar o item agora? (s/n) ").lower()
        if usar=="s":
            energia +=itens_diponiveis[item]["energia"]
            if itens_diponiveis[item]["perigo"]:
                print(f"⚠️ O item {item} era perigoso! Sua energia caiu.")
            else:
                print(f"💪 O item {item} aumentou sua energia!")
            inventario.remove(item)
        else:
            print("👉 O item foi guardado no inventário.")
    else:
        perigo=random.choice(["Cobra", "Tempestade", "Aranha Gigante", "Jacaré"])
        perigos.add(perigo)
        energia-=5
        print(f"⚡ Você enfrentou um perigo: {perigo}! Perdeu 5 de energia.")
    print(f"📦 Inventário: {inventario}")
    print(f"🚨 Perigos já enfrentados: {perigos}")
print("\n🎉 Parabéns! Você juntou energia suficiente e construiu uma jangada.")
print("Você escapou da Ilha Tech com sucesso! 🌊🚤")