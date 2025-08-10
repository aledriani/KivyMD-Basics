#!/usr/bin/env python3
"""
Script para executar a aplicação Calculadora de Área do Triângulo
"""

import sys
import subprocess
import os

def check_flet():
    """Verifica se o Flet está instalado"""
    try:
        import flet
        print(f"✅ Flet {flet.__version__} encontrado")
        return True
    except ImportError:
        print("❌ Flet não encontrado")
        return False

def install_flet():
    """Instala o Flet"""
    print("📦 Instalando Flet...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "flet==0.28.0"], check=True)
        print("✅ Flet instalado com sucesso!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao instalar Flet: {e}")
        return False

def run_app():
    """Executa a aplicação"""
    print("🚀 Iniciando Calculadora de Área do Triângulo...")
    
    # Verifica se o arquivo principal existe
    if not os.path.exists("triangulo_area.py"):
        print("❌ Arquivo triangulo_area.py não encontrado!")
        return False
    
    try:
        # Executa a aplicação
        subprocess.run([sys.executable, "triangulo_area.py"], check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao executar aplicação: {e}")
        return False
    except KeyboardInterrupt:
        print("\n👋 Aplicação encerrada pelo usuário")
        return True

def main():
    """Função principal"""
    print("📱 Calculadora de Área do Triângulo - Flet 0.28")
    print("=" * 50)
    
    # Verifica se o Flet está instalado
    if not check_flet():
        print("🔧 Instalando dependências...")
        if not install_flet():
            print("❌ Falha na instalação. Encerrando...")
            return 1
    
    print("\n🎯 Opções disponíveis:")
    print("1. Executar aplicação no navegador")
    print("2. Executar aplicação desktop")
    print("3. Sair")
    
    while True:
        try:
            choice = input("\nEscolha uma opção (1-3): ").strip()
            
            if choice == "1":
                print("🌐 Executando no navegador...")
                # Modifica temporariamente o arquivo para executar no navegador
                with open("triangulo_area.py", "r") as f:
                    content = f.read()
                
                # Substitui a linha de execução
                content = content.replace(
                    'ft.app(target=main, view=ft.AppView.WEB_BROWSER)',
                    'ft.app(target=main, view=ft.AppView.WEB_BROWSER)'
                )
                
                with open("triangulo_area.py", "w") as f:
                    f.write(content)
                
                run_app()
                break
                
            elif choice == "2":
                print("🖥️  Executando aplicação desktop...")
                # Modifica temporariamente o arquivo para executar como desktop
                with open("triangulo_area.py", "r") as f:
                    content = f.read()
                
                # Substitui a linha de execução
                content = content.replace(
                    'ft.app(target=main, view=ft.AppView.WEB_BROWSER)',
                    'ft.app(target=main)'
                )
                
                with open("triangulo_area.py", "w") as f:
                    f.write(content)
                
                run_app()
                break
                
            elif choice == "3":
                print("👋 Encerrando...")
                break
                
            else:
                print("❌ Opção inválida. Escolha 1, 2 ou 3.")
                
        except KeyboardInterrupt:
            print("\n👋 Encerrando...")
            break
        except Exception as e:
            print(f"❌ Erro: {e}")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())