#pip install -r requirements.txt
from faker import Faker

# Gerando dados falsos para testes
falso = Faker('pt_Br')

for _ in range(20):
    print(falso.name())

for _ in range(15):
    print(falso.cpf())
