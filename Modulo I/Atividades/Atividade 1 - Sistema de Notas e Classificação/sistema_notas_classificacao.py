print("===== Sistema de notas e classificação =====")
nota = float(input("Qual sua nota? "))

if nota >= 0 and nota <= 3.9:
    print("Reprovado")
elif nota >= 4 and nota <= 5.9:
    print("Recuperação")
elif nota >= 6 and nota <= 8.9:
    print("Aprovado")
elif nota >= 9 and nota <= 10:
    print("Aprovado com Excelência")
else:
    print("Nota inválida, escreva uma nota entre 0 a 10")
    print("Finalizando aplicação")