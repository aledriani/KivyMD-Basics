#!/usr/bin/env python3
"""
Script para gerar APK otimizado para Android
"""

import subprocess
import sys
import os
import shutil

def check_requirements():
    """Verifica se todos os requisitos estão instalados"""
    print("🔍 Verificando requisitos...")
    
    # Verifica Python
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("❌ Python 3.8+ é necessário")
        return False
    print(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    # Verifica Flet
    try:
        import flet
        print(f"✅ Flet {flet.__version__}")
    except ImportError:
        print("❌ Flet não encontrado")
        return False
    
    return True

def clean_build():
    """Limpa builds anteriores"""
    print("🧹 Limpando builds anteriores...")
    
    dirs_to_clean = ["./dist", "./build", "./__pycache__"]
    for dir_path in dirs_to_clean:
        if os.path.exists(dir_path):
            shutil.rmtree(dir_path)
            print(f"✅ Removido: {dir_path}")
    
    # Remove arquivos .pyc
    for root, dirs, files in os.walk("."):
        for file in files:
            if file.endswith(".pyc"):
                os.remove(os.path.join(root, file))
    
    print("✅ Limpeza concluída")

def build_android():
    """Gera o APK para Android"""
    print("📱 Gerando APK para Android...")
    
    # Comando de build otimizado
    cmd = [
        "flet", "pack", "triangulo_area.py",
        "--name", "Calculadora Triangulo",
        "--product-name", "Calculadora de Área do Triângulo",
        "--product-version", "1.0.0",
        "--product-description", "Aplicação para calcular a área de triângulos usando a fórmula: (Base × Altura) ÷ 2",
        "--icon", "📐",
        "--add-data", "README.md:.",
        "--distpath", "./dist",
        "--app-version", "1.0.0",
        "--app-id", "com.calculadora.triangulo",
        "--app-name", "Calculadora Triangulo",
        "--app-version-code", "1",
        "--app-version-name", "1.0.0",
        "--app-min-sdk-version", "21",
        "--app-target-sdk-version", "33",
        "--app-permissions", "android.permission.INTERNET",
        "--app-permissions", "android.permission.ACCESS_NETWORK_STATE",
        "--app-features", "android.hardware.touchscreen",
        "--app-features", "android.hardware.screen.portrait",
        "--app-features", "android.hardware.screen.landscape",
        "--app-orientation", "portrait",
        "--app-theme", "android:style/Theme.MaterialComponents.Light.NoActionBar",
        "--app-color-primary", "#1976D2",
        "--app-color-primary-dark", "#1565C0",
        "--app-color-accent", "#FF4081",
        "--app-color-primary-variant", "#1976D2",
        "--app-color-secondary", "#424242",
        "--app-color-secondary-variant", "#212121",
        "--app-color-surface", "#FFFFFF",
        "--app-color-background", "#F5F5F5",
        "--app-color-error", "#D32F2F",
        "--app-color-on-primary", "#FFFFFF",
        "--app-color-on-secondary", "#FFFFFF",
        "--app-color-on-surface", "#000000",
        "--app-color-on-background", "#000000",
        "--app-color-on-error", "#FFFFFF"
    ]
    
    print(f"🚀 Comando de build: {' '.join(cmd[:10])}...")
    print("-" * 60)
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("✅ APK gerado com sucesso!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro no build: {e}")
        if e.stderr:
            print(f"Stderr: {e.stderr}")
        return False

def list_generated_files():
    """Lista os arquivos gerados"""
    print("\n📋 Arquivos gerados:")
    print("-" * 40)
    
    if os.path.exists("./dist"):
        for file in os.listdir("./dist"):
            file_path = os.path.join("./dist", file)
            if os.path.isfile(file_path):
                size = os.path.getsize(file_path) / (1024 * 1024)  # MB
                print(f"📱 {file} ({size:.1f} MB)")
                
                if file.endswith('.apk'):
                    print(f"   📍 Caminho: {os.path.abspath(file_path)}")
    else:
        print("❌ Pasta dist não encontrada")

def main():
    """Função principal"""
    print("🚀 BUILD ANDROID - Calculadora de Área do Triângulo")
    print("=" * 60)
    
    # Verifica requisitos
    if not check_requirements():
        print("❌ Requisitos não atendidos. Encerrando...")
        return 1
    
    print("\n🔧 Iniciando processo de build...")
    
    # Limpa builds anteriores
    clean_build()
    
    # Gera o APK
    if build_android():
        print("\n🎉 BUILD CONCLUÍDO COM SUCESSO!")
        list_generated_files()
        
        print("\n📱 Instruções de instalação:")
        print("1. Transfira o APK para seu dispositivo Android")
        print("2. Ative a instalação de fontes desconhecidas nas configurações")
        print("3. Toque no APK para instalar")
        print("4. Abra a aplicação e comece a calcular!")
        
    else:
        print("\n❌ BUILD FALHOU!")
        print("🔧 Verifique os erros acima e tente novamente")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())