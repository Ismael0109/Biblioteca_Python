
'''
notas = pd.Series([9.0, 8.5, 2.45, 10.0])
print(notas)
'''
'''
dados_notas = {
    'Candidato': ['Ana', 'Bruno', 'Carlos', 'Diana'],
    'Nota_Objetiva': [85, 78, 92, 88],
    'Aprovado': [True, False, True, True]
}

df = pd.DataFrame(dados_notas)
print(df.loc[0:2, ['Candidato', 'Nota_Objetiva']])


'''
'''
import pandas as pd

# 1. Criamos um dicionário simulando dados de um concurso
dados = {
    'Candidato': ['Ana Maria', 'Bruno Silva', 'Carlos Eduardo', 'Diana Costa', 'Ismael Santana'],
    'Cargo': ['Técnico de TI', 'Técnico de TI', 'Pesquisador em Nanotecnologia', 'Analista de Sistemas', 'Pesquisador em Nanotecnologia'],
    'Idade': [22, 28, 35, 29, 17],
    'Nota_Objetiva': [85.5, 78.0, 92.5, 88.0, 95.0],
    'Aprovado': [True, False, True, True, True]
}

# 2. Transformamos o dicionário em um DataFrame
df_exportar = pd.DataFrame(dados)

# 3. Exportamos para o seu disco rígido (Criando o arquivo CSV)
df_exportar.to_csv('dados_concurso_pratica.csv', index=False, sep=';', encoding='utf-8-sig')

print("Arquivo salvo com sucesso!")
'''
'''
import pandas as pd

df = pd.read_csv('dados_concurso_pratica.csv', sep=';')

df_aprovados = df[df['Aprovado'] == True]

filtro_nano = df[df['Cargo'] == 'Pesquisador em Nanotecnologia']
media = filtro_nano['Idade'].mean()
df_aprovados.to_csv('aprovados_relatorio.csv', index= False, sep=';')
'''


import pandas as pd

df = pd.read_csv('resultado_final.csv', encoding='utf-8')

df_final = df.groupby(['Vendedor', 'Região'])['Vendas'].sum()
df_final.to_csv('result_22.csv', index=False, sep=';', encoding='utf-8')

'''
import numpy as np

dados_lab = {
    'Material': ['Grafeno', 'Fulerenos', 'Prata', 'Grafeno', 'Ouro', 'Prata'],
    'Tamanho_nm': [5.2, 1.0, 15.5, np.nan, 2.5, 14.8],
    'Eficiencia_pct': [98.5, 85.0, np.nan, 97.0, 99.2, 76.5],
    'Lote': ['A1', 'A1', 'B2', 'B2', 'C3', 'C3']
}
df_materiais = pd.DataFrame(dados_lab)

quant = df_materiais.isna().sum(True)

media = df_materiais['Tamanho_nm'].mean()
df_materiais = df_materiais.fillna({'Tamanho_nm': media})

df_materiais = df_materiais.dropna(subset=['Eficiencia_pct'])

df_eficiencia_media = df_materiais.groupby("Material")['Eficiencia_pct'].mean()
print(df_materiais.groupby(['Tamanho_nm', '']))
'''
'''
import pandas as pd

# Tabela de Usuários do Portal
usuarios = {
    'ID_Usuario': [101, 102, 103, 104],
    'Nome': ['Lucas', 'Samira', 'João', 'Clara'],
    'Curso': ['Desenvolvimento', 'Design', 'Mecânica', 'Desenvolvimento']
}
df_usuarios = pd.DataFrame(usuarios)

# Tabela de Acessos ao Sistema
acessos = {
    'ID_User': [101, 102, 101, 105], # Note o usuário 105 (não existe na tabela de usuários)
    'Minutos_Online': [120, 45, 60, 300],
    'Plataforma': ['Web', 'Mobile', 'Mobile', 'Web']
}
df_acessos = pd.DataFrame(acessos)

df_unificado = pd.merge(df_usuarios, df_acessos, left_on='ID_Usuario', right_on='ID_User')

'''