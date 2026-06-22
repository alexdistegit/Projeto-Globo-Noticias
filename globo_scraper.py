
import requests
from bs4 import BeautifulSoup
import pandas as pd

def raspar_noticias_globo(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Verifica se a requisição foi bem-sucedida
        soup = BeautifulSoup(response.content, 'html.parser')
        
        noticias = []
        links = []
        
        # Encontrar os elementos que contêm as notícias e os links
        elementos = soup.find_all('a', class_='post__link')
        
        for elemento in elementos:
            titulo = elemento.get('title')
            link = elemento.get('href')
            
            if titulo and link:
                noticias.append(titulo)
                links.append(link)
        
        return noticias, links
        
    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar a URL: {e}")
        return None, None

def salvar_em_excel(noticias, links, nome_arquivo='noticias_globo.xlsx'):
    if noticias and links:
        df = pd.DataFrame({
            'NOTÍCIAS': noticias,
            'HIPERLINKS': links
        })
        
        try:
            df.to_excel(nome_arquivo, index=False)
            print(f"Notícias salvas com sucesso no arquivo '{nome_arquivo}'")
        except Exception as e:
            print(f"Erro ao salvar o arquivo Excel: {e}")
    else:
        print("Nenhuma notícia para salvar.")

if __name__ == "__main__":
    url_globo = 'https://www.globo.com/'
    noticias, links = raspar_noticias_globo(url_globo)
    
    if noticias and links:
        salvar_em_excel(noticias, links)

