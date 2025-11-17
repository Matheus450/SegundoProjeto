import pandas as pd
import csv

df = pd.read_csv("IMDB Top 250 Movies.csv", sep=",", encoding="utf-8")

df["year"] = pd.to_numeric(df["year"], errors="coerce")
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
df["run_time"] = pd.to_numeric(df["run_time"], errors="coerce")
df["rank"] = pd.to_numeric(df["rank"], errors="coerce")

df["decada"] = (df["year"] // 10) * 10
decada = df["decada"]
print(decada)

filmes_decada = df["decada"].value_counts().sort_index()
print(filmes_decada)

decada_mais_filme = filmes_decada.idxmax()
print(f"A decada com mais filmes é a decada de: {decada_mais_filme}")

resumo_decadas = df.groupby('decada').agg(
    nota_media=('rating', 'mean'),
    duracao_media=('run_time', 'mean')
).reset_index()
print(resumo_decadas)
resumo_decadas.to_csv("resumo_decadas.csv", index=False)

print(df["directors"].dropna().unique())
print("Total de diretores diferentes:", df["directors"].nunique())

top5_diretores = df["directors"].value_counts().head(5)
print(top5_diretores)

nota_media_diretores = df.groupby("directors").agg(
    qtd_filmes=("name", "count"),
    nota_media_do_diretor=("rating", "mean")
)
nota_media_diretores = nota_media_diretores[nota_media_diretores["qtd_filmes"] >= 3]
nota_media_diretores = nota_media_diretores.sort_values(by="nota_media_do_diretor", ascending=False)
print(nota_media_diretores)

melhor = df.loc[df["rating"].idxmax()]
print("Diretor do filme mais bem avaliado:", melhor["directors"])
print("Filme:", melhor["name"])
print("Nota:", melhor["rating"])

nota_media_diretores.to_csv("ranking_diretores.csv", index=False)

def categorizar_duracao(duracao):
    if duracao < 90:
        return 'Curto'
    elif duracao <= 150:
        return 'Médio'
    else:
        return 'Longo'

df['Categoria_Duracao'] = df['run_time'].apply(categorizar_duracao)

categorias = df['Categoria_Duracao'].value_counts()
print("Quantidade de filmes por categoria de duração:")
print(categorias)

nota_por_categoria = df.groupby('Categoria_Duracao')['rating'].mean()
print("Nota média por categoria de duração:")
print(nota_por_categoria)

categoria_mais_comum = categorias.idxmax()
print(f"A categoria mais comum é: {categoria_mais_comum}")

filmes_por_ano = df['year'].value_counts().sort_index()
print("Quantidade de filmes por ano:")
print(filmes_por_ano)

ano_mais_filmes = filmes_por_ano.idxmax()
print(f"O ano com mais filmes no Top 250 é: {ano_mais_filmes}")

filmes_anos_90 = df[(df['year'] >= 1990) & (df['year'] <= 1999) & (df['rating'] > 3)]
print(filmes_anos_90[['name', 'year', 'rating']])
filmes_anos_90.to_csv("filmes_anos_90.csv", index=False)

qtd_love = df['name'].str.contains("Love", case=False, na=False).sum()
print(f"Quantidade de filmes com 'Love' no título: {qtd_love}")

filtro = df['name'].str.contains(r"\b(War|God|King)\b", case=False, na=False)
filmes_war_god_king = df[filtro][['name', 'year', 'rating']]
print("Filmes com 'War', 'God' ou 'King' no título:")
print(filmes_war_god_king)

df['titulo_maiusculo'] = df['name'].str.upper()
print(df['titulo_maiusculo'])

qtd_titulos_longos = df['name'].str.len().gt(25).sum()
print(f"Número de títulos com mais de 25 caracteres: {qtd_titulos_longos}")

titulo_mais_longo = df.loc[df['name'].str.len().idxmax()]
print(f"Título mais longo: {titulo_mais_longo['name']} ({len(titulo_mais_longo['name'])} caracteres)")

filtro_6_1 = (df['rating'] >= 8) & (df['run_time'] <= 100) & (df['year'] > 2000)
filmes_filtrados_6_1 = df[filtro_6_1][['name', 'year', 'rating', 'run_time']]
print("Filmes com nota ≥ 8, duração ≤ 100 min, lançados após 2000:")
print(filmes_filtrados_6_1)

filtro_6_2 = (
    (df['run_time'] >= 120) &
    (df['run_time'] <= 150) &
    (df['directors'].str.contains("Christopher Nolan", na=False)) &
    (df['rank'] <= 50)
)
filmes_nolan = df[filtro_6_2][['rank', 'name', 'year', 'rating', 'run_time', 'directors']]
print("Filmes de Christopher Nolan com duração entre 120-150min no Top 50:")
print(filmes_nolan)
filmes_nolan.to_csv("filmes_nolan.csv", index=False)

filtro_6_3 = df['name'].str.startswith('A') & (df['rating'] > 8.0)
filmes_com_a = df[filtro_6_3][['name', 'year', 'rating']]
print("Filmes que começam com 'A' e nota > 8.0:")
print(filmes_com_a)

filtro_6_4 = ~df['directors'].str.contains("Steven Spielberg", na=False)
filmes_sem_spielberg = df[filtro_6_4][['name', 'year', 'directors']]
print("Filmes que não foram dirigidos por Steven Spielberg:")
print(filmes_sem_spielberg) 