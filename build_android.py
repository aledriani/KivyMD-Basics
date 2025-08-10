#!/usr/bin/env python3
"""
Script para gerar APK da aplicação Calculadora de Área do Triângulo
"""

import subprocess
import sys
import os

def main():
    print("🚀 Gerando APK para Android...")
    print("=" * 50)
    
    try:
        # Verifica se o Flet está instalado
        import flet
        print(f"✅ Flet {flet.__version__} encontrado")
    except ImportError:
        print("❌ Flet não encontrado. Instalando...")
        subprocess.run([sys.executable, "-m", "pip", "install", "flet==0.28.0"], check=True)
        print("✅ Flet instalado com sucesso!")
    
    # Comando para gerar o APK
    cmd = [
        "flet", "pack", "triangulo_area.py",
        "--name", "Calculadora Triangulo",
        "--product-name", "Calculadora de Área do Triângulo",
        "--product-version", "1.0.0",
        "--product-description", "Aplicação para calcular a área de triângulos",
        "--icon", "📐",
        "--add-data", "README.md:.",
        "--distpath", "./dist"
    ]
    
    print("📱 Executando comando de build...")
    print(f"Comando: {' '.join(cmd)}")
    print("-" * 50)
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("✅ APK gerado com sucesso!")
        print("📁 Verifique a pasta 'dist' para o arquivo APK")
        
        # Lista arquivos na pasta dist
        if os.path.exists("./dist"):
            print("\n📋 Arquivos gerados:")
            for file in os.listdir("./dist"):
                if file.endswith('.apk'):
                    file_path = os.path.join("./dist", file)
                    size = os.path.getsize(file_path) / (1024 * 1024)  # MB
                    print(f"  📱 {file} ({size:.1f} MB)")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao gerar APK: {e}")
        print(f"Stderr: {e.stderr}")
        return 1
    
    print("\n🎉 Build concluído com sucesso!")
    print("📱 O APK está pronto para ser instalado em dispositivos Android")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())