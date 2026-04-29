import os
import sys
from openai import OpenAI
from openai import AuthenticationError, APIConnectionError, RateLimitError, BadRequestError

# Configurar encoding para Windows
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def limpar_chave(chave):
    """Remove espacos, aspas e quebras de linha da chave"""
    if not chave:
        return chave
    chave = chave.strip()
    chave = chave.replace('\n', '').replace('\r', '')
    chave = chave.strip('"').strip("'")
    return chave

def main():
    print("="*60)
    print("CONEXAO COM API OPENAI")
    print("="*60)
    
    # Sua chave real
    chave_direta = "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"
    
    # Tentar obter do ambiente ou usar a chave direta
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key or api_key == "sk-sua-chave-aqui":
        print("\n[INFO] Usando chave fornecida no codigo")
        api_key = chave_direta
    else:
        print("\n[INFO] Usando chave da variavel de ambiente")
    
    # Limpar e validar chave
    api_key = limpar_chave(api_key)
    
    # Verificar formato da chave (aceita tanto sk- quanto sk-proj-)
    if not (api_key.startswith('sk-') or api_key.startswith('sk-proj-')):
        print(f"\n[ERRO] Formato de chave invalido")
        print(f"A chave deve comecar com 'sk-' ou 'sk-proj-'")
        print(f"Inicio encontrado: {api_key[:10]}...")
        return
    
    # Verificar tamanho minimo
    if len(api_key) < 30:
        print(f"\n[ERRO] Chave muito curta: {len(api_key)} caracteres")
        print("Uma chave OpenAI valida tem cerca de 150-200 caracteres")
        return
    
    print(f"\n[OK] Chave validada:")
    print(f"  Formato: {'sk-proj' if api_key.startswith('sk-proj') else 'sk'}")
    print(f"  Tamanho: {len(api_key)} caracteres")
    print(f"  Inicio: {api_key[:25]}...")
    print(f"  Final: ...{api_key[-15:]}")
    
    # Testar conexão
    try:
        print("\n[INFO] Conectando a OpenAI API...")
        print("[INFO] Isso pode levar alguns segundos...")
        
        client = OpenAI(api_key=api_key)
        
        pergunta = "Explique em uma frase o que e uma API."
        
        print(f"\n[INFO] Enviando pergunta: {pergunta}")
        print("[INFO] Aguardando resposta...\n")
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # Usando modelo gratuito
            messages=[
                {"role": "user", "content": pergunta}
            ],
            max_tokens=100,
            temperature=0.7
        )
        
        resposta_texto = response.choices[0].message.content
        
        print("="*60)
        print("RESPOSTA DA API")
        print("="*60)
        print(f"\nPERGUNTA: {pergunta}")
        print(f"\nRESPOSTA:\n{resposta_texto}")
        
        # Mostrar estatisticas
        if hasattr(response, 'usage'):
            print(f"\n{'='*60}")
            print("ESTATISTICAS")
            print("="*60)
            print(f"Tokens de entrada: {response.usage.prompt_tokens}")
            print(f"Tokens de saida: {response.usage.completion_tokens}")
            print(f"Total de tokens: {response.usage.total_tokens}")
        
        print("\n[SUCESSO] Conexao realizada com sucesso!")
        
    except AuthenticationError as e:
        print(f"\n[ERRO DE AUTENTICACAO]")
        print(f"Detalhe: {e}")
        print("\nPossiveis causas:")
        print("  - Chave invalida ou revogada")
        print("  - Chave sem permissao para este modelo")
        print("  - Conta sem creditos")
        
    except RateLimitError as e:
        print(f"\n[ERRO DE QUOTA]")
        print(f"Detalhe: {e}")
        print("\n" + "="*60)
        print("VOCE EXCEDEU SUA QUOTA!")
        print("="*60)
        print("\nSua chave nao tem creditos suficientes ou expirou.")
        print("\nSolucoes:")
        print("  1. Acesse: https://platform.openai.com/account/usage")
        print("  2. Verifique seu saldo atual")
        print("  3. Adicione metodo de pagamento em:")
        print("     https://platform.openai.com/account/billing")
        print("  4. Ou crie uma nova conta (ganha US$5 gratis)")
        
    except APIConnectionError as e:
        print(f"\n[ERRO DE CONEXAO]")
        print(f"Detalhe: {e}")
        print("\nVerifique sua internet e firewall")
        
    except BadRequestError as e:
        print(f"\n[ERRO NA REQUISICAO]")
        print(f"Detalhe: {e}")
        
    except Exception as e:
        print(f"\n[ERRO INESPERADO]")
        print(f"Tipo: {type(e).__name__}")
        print(f"Detalhe: {e}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[INTERROMPIDO] Usuario cancelou a execucao")
    except Exception as e:
        print(f"\n[ERRO FATAL] {e}")